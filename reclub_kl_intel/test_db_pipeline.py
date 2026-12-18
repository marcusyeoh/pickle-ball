#!/usr/bin/env python3
"""Unit & integration tests for the KL Pickleball rolling-horizon SQLite pipeline."""

from __future__ import annotations

import gc
from pathlib import Path
import sys
import tempfile

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from collect_reclub_kl import classify_geography  # noqa: E402
from db_store import configure_console_utf8, init_db, upsert_meet_and_snapshot  # noqa: E402
from export_market_json import build_export_payload  # noqa: E402


def run_tests() -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        db_path = Path(tmp_dir) / "test_reclub.db"
        conn = init_db(db_path)
        try:
            # 1. T+1 on Day 1 becoming T+0 on Day 2 (zero duplicates + price drop RM 28 -> RM 18)
            day1_rec = {
                "meet_code": "TEST01",
                "url": "https://reclub.co/m/TEST01",
                "title": "Friday Night Social 6pax/court",
                "club_name": "PJ Pickle Club",
                "club_url": "https://reclub.co/clubs/@pj-pickle",
                "date_iso": "2026-12-19",
                "day_of_week": "Saturday",
                "is_weekend": True,
                "start_time_str": "8:00 PM",
                "start_hour_24": 20.0,
                "is_peak": True,
                "duration_hours": 2.0,
                "is_ended": False,
                "is_cancelled": False,
                "venue_name": "Test PJ Court",
                "address": "Seksyen 13, Petaling Jaya, Selangor",
                "area_region": "Selangor / Klang Valley",
                "sub_area": "Petaling Jaya",
                "latitude": 3.112345,
                "longitude": 101.634567,
                "fee_myr": 28.0,
                "fee_raw": "Per Player MYR 28.00",
                "rate_per_hour_myr": 14.0,
                "max_players": 12,
                "num_players": 6,
            }
            upsert_meet_and_snapshot(conn, day1_rec, snapshot_date="2026-12-18", observed_at="2026-12-18T00:00:00Z")

            day2_rec = dict(day1_rec)
            day2_rec["fee_myr"] = 18.0
            day2_rec["rate_per_hour_myr"] = 9.0
            day2_rec["num_players"] = 11
            # Simulate missing GPS on Day 2 to verify real venue_gps is NEVER overwritten by centroid
            day2_rec["latitude"] = None
            day2_rec["longitude"] = None
            upsert_meet_and_snapshot(conn, day2_rec, snapshot_date="2026-12-19", observed_at="2026-12-19T00:00:00Z")
            conn.commit()

            # Check exactly 1 row in meets_current
            mc_rows = conn.execute("SELECT * FROM meets_current WHERE meet_code = 'TEST01'").fetchall()
            assert len(mc_rows) == 1, f"Expected 1 row in meets_current, got {len(mc_rows)}"
            mc = mc_rows[0]
            assert mc["initial_fee_myr"] == 28.0, f"Expected initial_fee_myr=28.0, got {mc['initial_fee_myr']}"
            assert mc["fee_myr"] == 18.0, f"Expected fee_myr=18.0, got {mc['fee_myr']}"
            assert mc["num_players"] == 11, f"Expected num_players=11, got {mc['num_players']}"

            # Check 2 snapshot rows with lead_days 1 and 0
            snaps = conn.execute(
                "SELECT * FROM meet_snapshots WHERE meet_code = 'TEST01' ORDER BY snapshot_date"
            ).fetchall()
            assert len(snaps) == 2, f"Expected 2 snapshots, got {len(snaps)}"
            assert snaps[0]["lead_days"] == 1 and snaps[0]["fee_myr"] == 28.0
            assert snaps[1]["lead_days"] == 0 and snaps[1]["fee_myr"] == 18.0

            # Check venue GPS preservation
            v_row = conn.execute("SELECT * FROM venues WHERE venue_key = ?", (mc["venue_key"],)).fetchone()
            assert v_row["coord_source"] == "venue_gps", f"Expected venue_gps, got {v_row['coord_source']}"
            assert abs(v_row["latitude"] - 3.112345) < 1e-6

            # 2. Cancellation at T+0 removes from active export while preserving DB history
            cancel_rec = dict(day2_rec)
            cancel_rec["meet_code"] = "CANC01"
            cancel_rec["url"] = "https://reclub.co/m/CANC01"
            cancel_rec["is_cancelled"] = True
            upsert_meet_and_snapshot(conn, cancel_rec, snapshot_date="2026-12-19", observed_at="2026-12-19T00:00:00Z")
            conn.commit()
        finally:
            conn.close()
            gc.collect()

        payload = build_export_payload(db_path, ref_date_arg="2026-12-19")
        codes = {m["code"] for m in payload["meets"]}
        assert "TEST01" in codes, "TEST01 should be in exported meets"
        assert "CANC01" not in codes, "Cancelled CANC01 must be excluded from active exported meets"
        t_item = next(m for m in payload["meets"] if m["code"] == "TEST01")
        assert t_item["price_delta_myr"] == -10.0, f"Expected price_delta_myr=-10.0, got {t_item['price_delta_myr']}"
        assert t_item["lead_days"] == 0
        assert t_item["window_bucket"] == "target_4day"

        # 3. Verify classify_geography fix for Hyprground Pickleball S19 (PJ Selangor + KL club name)
        is_kl, region, sub_area, _pc, _err = classify_geography(
            venue_name="Hyprground Pickleball S19",
            address="116, Jalan Professor Khoo Kay Kim, Seksyen 19, Petaling Jaya, Selangor, Malaysia",
            club_name="PerfectSports Pickleball Club [Kuala Lumpur]",
            full_text="Non Stop Drills with Josh Jenkins",
        )
        assert is_kl is True
        assert region == "Selangor / Klang Valley", f"Got wrong region: {region}"
        assert sub_area == "Petaling Jaya", f"Got wrong sub_area: {sub_area}"

        # 4. Verify Jalan Ampang KL still resolves to KL City (not Ampang Selangor)
        is_kl2, region2, sub_area2, _pc2, _err2 = classify_geography(
            venue_name="Pickle World @ AMP",
            address="285, Jln Ampang, Desa Pahlawan, Kuala Lumpur, Wilayah Persekutuan Kuala Lumpur, Malaysia",
            club_name="Pickle Raver",
            full_text="Session 6 Courts",
        )
        assert is_kl2 is True
        assert region2 == "KL City", f"Got wrong region for Jln Ampang KL: {region2}"
        assert sub_area2 == "Kuala Lumpur", f"Got wrong sub_area for Jln Ampang KL: {sub_area2}"

    print("ALL TESTS PASSED: T+1->T+0 deduplication, price drop tracking, cancellation filtering, GPS preservation, and geography fixes.")


if __name__ == "__main__":
    configure_console_utf8()
    run_tests()
