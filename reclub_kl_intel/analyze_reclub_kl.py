#!/usr/bin/env python3
"""
Analytics Engine, Executive Markdown Report & Offline Interactive Dashboard Generator
for Greater KL / Klang Valley Reclub Pickleball Market Intelligence.

Uses ONLY Python 3.12 standard library. Reads `kl_meets_raw.json` and deterministically
generates:
  - reclub_kl_intel/data/summary_stats.json
  - reclub_kl_intel/KL_RECLUB_MARKET_REPORT.md
  - reclub_kl_intel/dashboard.html
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from datetime import date, datetime, timezone
import html
import json
import math
from pathlib import Path
import re
import sys
from typing import Any


PRIMARY_START_DATE = "2026-12-17"
PRIMARY_END_DATE = "2026-12-20"
PRIMARY_DATES = {"2026-12-17", "2026-12-18", "2026-12-19", "2026-12-20"}

SKILL_BUCKETS = [
    "Open / All Levels / Unspecified",
    "Beginner (<2.5)",
    "Low Intermediate (2.5–2.99)",
    "Intermediate (3.0–3.49)",
    "Advanced (3.5+)",
]

SESSION_PRICE_BANDS = [
    ("<20", lambda v: v < 20.0),
    ("20-24", lambda v: 20.0 <= v < 25.0),
    ("25-29", lambda v: 25.0 <= v < 30.0),
    ("30-34", lambda v: 30.0 <= v < 35.0),
    ("35-39", lambda v: 35.0 <= v < 40.0),
    ("40+", lambda v: v >= 40.0),
]

HOURLY_RATE_BANDS = [
    ("<8", lambda v: v < 8.0),
    ("8-10", lambda v: 8.0 <= v < 10.0),
    ("10-12", lambda v: 10.0 <= v < 12.0),
    ("12-15", lambda v: 12.0 <= v < 15.0),
    ("15+", lambda v: v >= 15.0),
]

REGIONS = ["KL City", "Selangor / Klang Valley"]


def configure_console_utf8() -> None:
    """Safely configure stdout/stderr to UTF-8 on Windows PowerShell."""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if callable(reconfigure):
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def to_float(value: Any) -> float | None:
    """Convert a value to finite float, returning None if missing or invalid."""
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        f = float(value)
        return f if math.isfinite(f) else None
    if isinstance(value, str):
        cleaned = value.strip()
        if not cleaned or cleaned.lower() in {"null", "none", "n/a", "na", "-", ""}:
            return None
        cleaned = re.sub(r"^(MYR|RM)\s*", "", cleaned, flags=re.IGNORECASE).replace(",", "")
        try:
            f = float(cleaned)
            return f if math.isfinite(f) else None
        except ValueError:
            return None
    return None


def linear_percentile(sorted_vals: list[float], q: float) -> float | None:
    """Compute quantile q in [0, 1] using linear interpolation on sorted values."""
    n = len(sorted_vals)
    if n == 0:
        return None
    if n == 1:
        return sorted_vals[0]
    pos = q * (n - 1)
    lo = math.floor(pos)
    hi = math.ceil(pos)
    if lo == hi:
        return sorted_vals[lo]
    frac = pos - lo
    return sorted_vals[lo] * (1.0 - frac) + sorted_vals[hi] * frac


def compute_numeric_stats(total_count: int, raw_values: list[float | None]) -> dict[str, Any]:
    """
    Compute summary statistics dict:
    {count, priced_count, mean, median, p25, p75, min, max}
    using linear-interpolation percentiles rounded cleanly to 2 decimals.
    """
    vals = sorted(v for v in raw_values if v is not None and math.isfinite(v))
    priced_count = len(vals)
    if priced_count == 0:
        return {
            "count": total_count,
            "priced_count": 0,
            "mean": None,
            "median": None,
            "p25": None,
            "p75": None,
            "min": None,
            "max": None,
        }
    mean_val = sum(vals) / priced_count
    return {
        "count": total_count,
        "priced_count": priced_count,
        "mean": round(mean_val, 2),
        "median": round(linear_percentile(vals, 0.50), 2),  # type: ignore[arg-type]
        "p25": round(linear_percentile(vals, 0.25), 2),  # type: ignore[arg-type]
        "p75": round(linear_percentile(vals, 0.75), 2),  # type: ignore[arg-type]
        "min": round(vals[0], 2),
        "max": round(vals[-1], 2),
    }


def compute_metric_pair(records: list[dict[str, Any]]) -> dict[str, Any]:
    """Compute fee_myr and rate_per_hour_myr stats for a slice of records."""
    n = len(records)
    return {
        "fee_myr": compute_numeric_stats(n, [r["fee_myr"] for r in records]),
        "rate_per_hour_myr": compute_numeric_stats(n, [r["rate_per_hour_myr"] for r in records]),
    }


def normalize_skill_bucket(raw_bucket: str | None, dupr_min: float | None, skill_raw: str | None) -> str:
    """Normalize skill bucket into one of the 5 canonical buckets."""
    if raw_bucket:
        rb = raw_bucket.strip()
        for b in SKILL_BUCKETS:
            if rb == b:
                return b
        # Handle ASCII hyphen variant
        rb_norm = rb.replace("-", "–")
        for b in SKILL_BUCKETS:
            if rb_norm == b:
                return b
        low = rb.lower()
        if "beginner" in low or "<2.5" in low:
            return "Beginner (<2.5)"
        if "low intermediate" in low or "2.5" in low:
            return "Low Intermediate (2.5–2.99)"
        if "intermediate" in low or "3.0" in low:
            return "Intermediate (3.0–3.49)"
        if "advanced" in low or "3.5" in low or "4.0" in low:
            return "Advanced (3.5+)"
    if dupr_min is not None:
        if dupr_min < 2.5:
            return "Beginner (<2.5)"
        if dupr_min < 3.0:
            return "Low Intermediate (2.5–2.99)"
        if dupr_min < 3.5:
            return "Intermediate (3.0–3.49)"
        return "Advanced (3.5+)"
    if skill_raw:
        sr = skill_raw.lower()
        if "beginner" in sr or "newbie" in sr:
            return "Beginner (<2.5)"
        if "advanced" in sr:
            return "Advanced (3.5+)"
        if "intermediate" in sr:
            return "Intermediate (3.0–3.49)"
    return "Open / All Levels / Unspecified"


def parse_start_hour_24(time_str: str | None) -> float | None:
    """Parse start hour in 24h decimal form from time strings like '7:55 PM' or '20:00'."""
    if not time_str:
        return None
    s = time_str.strip()
    m = re.search(r"(\d{1,2})(?::(\d{2}))?\s*(AM|PM)\b", s, flags=re.IGNORECASE)
    if m:
        hh = int(m.group(1))
        mm = int(m.group(2) or 0)
        ampm = m.group(3).upper()
        if ampm == "PM" and hh != 12:
            hh += 12
        elif ampm == "AM" and hh == 12:
            hh = 0
        return hh + mm / 60.0
    m24 = re.search(r"\b([01]?\d|2[0-3]):([0-5]\d)\b", s)
    if m24:
        return int(m24.group(1)) + int(m24.group(2)) / 60.0
    return None


def classify_time_splits(record: dict[str, Any]) -> tuple[str, str, str]:
    """Return (weekday_name, day_type, peak_type)."""
    date_iso = (record.get("date_iso") or "").strip()
    weekday_name = (record.get("day_of_week") or record.get("weekday") or "").strip()
    is_weekend: bool | None = record.get("is_weekend") if isinstance(record.get("is_weekend"), bool) else None

    if re.match(r"^\d{4}-\d{2}-\d{2}$", date_iso):
        try:
            dt = date.fromisoformat(date_iso)
            if not weekday_name:
                weekday_name = dt.strftime("%A")
            if is_weekend is None:
                is_weekend = dt.weekday() >= 5
        except ValueError:
            pass

    if is_weekend is None and weekday_name:
        low_wd = weekday_name.lower()[:3]
        if low_wd in {"sat", "sun"}:
            is_weekend = True
        elif low_wd in {"mon", "tue", "wed", "thu", "fri"}:
            is_weekend = False

    if is_weekend is None:
        day_type = "Unknown"
    elif is_weekend:
        day_type = "Weekend"
    else:
        day_type = "Weekday"

    is_peak_raw = record.get("is_peak")
    if isinstance(is_peak_raw, bool):
        peak_type = "Peak (After 6pm / Weekend)" if is_peak_raw else "Off-Peak (Weekday <6pm)"
        return weekday_name, day_type, peak_type

    start_time_raw = (
        record.get("start_time_str")
        or record.get("start_time")
        or record.get("time_str")
        or record.get("time")
        or record.get("date_str")
        or ""
    )
    start_hour = to_float(record.get("start_hour_24"))
    if start_hour is None:
        start_hour = parse_start_hour_24(str(start_time_raw))

    if is_weekend is True:
        peak_type = "Peak (After 6pm / Weekend)"
    elif is_weekend is False:
        if start_hour is None:
            peak_type = "Unknown"
        elif start_hour >= 18.0:
            peak_type = "Peak (After 6pm / Weekend)"
        else:
            peak_type = "Off-Peak (Weekday <6pm)"
    else:
        peak_type = "Unknown"

    return weekday_name, day_type, peak_type


def classify_format(record: dict[str, Any]) -> tuple[str, dict[str, bool]]:
    """
    Classify meet format into mutually exclusive primary category:
    'King Court', 'DUPR-Rated', 'Coaching / Drill', or 'Social', plus non-exclusive flags.
    """
    format_tags = str(record.get("format_tags") or "").lower()
    title_blob = f"{record.get('title') or ''} {record.get('format_raw') or ''} {record.get('format_type') or ''} {format_tags}".lower()

    has_king = bool(record.get("is_king_court") is True or re.search(r"\b(king\s*(of\s*(the\s*)?)?court|koc|queen\s*court)\b", title_blob))
    has_dupr = bool(record.get("is_dupr_rated") is True or re.search(r"\bdupr\b", title_blob))
    has_coaching = bool("coaching" in format_tags or "drill" in format_tags or re.search(r"\b(coaching|clinic|1-to-1|1 on 1|1 on 2|private coach)\b", title_blob))
    has_social = bool(record.get("is_social") is True or re.search(r"\b(social|open\s*play|casual|mixer|fun\s*play)\b", title_blob))
    has_ladder = bool("ladder" in format_tags or "ladder" in title_blob)
    has_competitive = bool("competitive" in format_tags or "challenge" in format_tags)

    if has_king:
        primary = "King Court"
    elif has_dupr:
        primary = "DUPR-Rated"
    elif has_coaching and not has_social:
        primary = "Coaching / Drill"
    else:
        primary = "Social"

    flags = {
        "social": has_social or primary == "Social",
        "king_court": has_king,
        "dupr_rated": has_dupr,
        "coaching_drill": has_coaching,
        "ladder": has_ladder,
        "competitive": has_competitive,
    }
    return primary, flags


def normalize_record(raw: dict[str, Any]) -> dict[str, Any]:
    """Normalize a raw collector meet dictionary into a clean canonical analytics record."""
    url = str(raw.get("url") or raw.get("canonical_url") or "").strip()
    code_match = re.search(r"/m/([A-Za-z0-9_-]+)", url)
    meet_code = str(raw.get("meet_code") or (code_match.group(1) if code_match else "")).strip()

    title = str(raw.get("title") or raw.get("name") or meet_code or "Untitled Meet").strip()
    date_iso = str(raw.get("date_iso") or "").strip()
    is_ended = bool(raw.get("is_ended", False))

    raw_window = str(raw.get("window_bucket") or "").strip()
    # Strict enforcement: Primary target_4day ONLY if date in 2026-12-17..2026-12-20 AND NOT is_ended
    if raw_window == "target_4day" and (is_ended or date_iso not in PRIMARY_DATES):
        window_bucket = "benchmark_recent" if is_ended or (date_iso and date_iso < PRIMARY_START_DATE) else (
            "benchmark_upcoming" if date_iso and date_iso > PRIMARY_END_DATE else "undated"
        )
    elif date_iso in PRIMARY_DATES and not is_ended and raw_window in {"", "target_4day"}:
        window_bucket = "target_4day"
    elif raw_window in {"target_4day", "benchmark_upcoming", "benchmark_recent", "undated"}:
        window_bucket = raw_window
    elif is_ended or (date_iso and date_iso < PRIMARY_START_DATE):
        window_bucket = "benchmark_recent"
    elif date_iso and date_iso > PRIMARY_END_DATE:
        window_bucket = "benchmark_upcoming"
    else:
        window_bucket = "undated"

    area_region = str(raw.get("area_region") or "").strip()
    if area_region not in REGIONS:
        low_area = area_region.lower()
        if "kl" in low_area or "kuala lumpur" in low_area:
            area_region = "KL City"
        elif "selangor" in low_area or "klang" in low_area or "pj" in low_area:
            area_region = "Selangor / Klang Valley"
        else:
            area_region = "Selangor / Klang Valley"

    sub_area = str(raw.get("sub_area") or "").strip() or "Unspecified"
    venue = str(raw.get("venue") or raw.get("venue_name") or raw.get("location") or "").strip() or "Unspecified Venue"
    club_name = str(raw.get("club_name") or raw.get("club") or raw.get("host_club") or "").strip() or "Unspecified Club"
    club_url = str(raw.get("club_url") or "").strip()

    fee_myr = to_float(raw.get("fee_myr"))
    duration_hours = to_float(raw.get("duration_hours"))
    rate_per_hour_myr = to_float(raw.get("rate_per_hour_myr"))
    if rate_per_hour_myr is None and fee_myr is not None and duration_hours is not None and duration_hours > 0:
        rate_per_hour_myr = round(fee_myr / duration_hours, 2)

    dupr_min = to_float(raw.get("dupr_min"))
    dupr_max = to_float(raw.get("dupr_max"))
    skill_raw = str(raw.get("skill_raw") or "").strip()
    skill_bucket = normalize_skill_bucket(raw.get("skill_bucket"), dupr_min, skill_raw)

    weekday_name, day_type, peak_type = classify_time_splits(raw)
    format_category, format_flags = classify_format(raw)
    time_display = str(
        raw.get("start_time_str") or raw.get("start_time") or raw.get("time_str") or raw.get("time") or ""
    ).strip()
    start_hour_24 = to_float(raw.get("start_hour_24"))
    if start_hour_24 is None:
        start_hour_24 = parse_start_hour_24(time_display)

    return {
        "meet_code": meet_code,
        "url": url,
        "title": title,
        "window_bucket": window_bucket,
        "pool_group": "primary" if window_bucket == "target_4day" else ("benchmark" if window_bucket in {"benchmark_upcoming", "benchmark_recent"} else "undated"),
        "is_ended": is_ended,
        "date_iso": date_iso,
        "weekday": weekday_name,
        "time_display": time_display,
        "start_hour_24": start_hour_24,
        "day_type": day_type,
        "peak_type": peak_type,
        "area_region": area_region,
        "sub_area": sub_area,
        "venue": venue,
        "club_name": club_name,
        "club_url": club_url,
        "fee_myr": round(fee_myr, 2) if fee_myr is not None else None,
        "duration_hours": round(duration_hours, 2) if duration_hours is not None else None,
        "rate_per_hour_myr": round(rate_per_hour_myr, 2) if rate_per_hour_myr is not None else None,
        "dupr_min": dupr_min,
        "dupr_max": dupr_max,
        "skill_raw": skill_raw,
        "skill_bucket": skill_bucket,
        "format_category": format_category,
        "format_flags": format_flags,
        "players_count": raw.get("players_count"),
        "spots_total": raw.get("spots_total"),
    }


def compute_skill_distribution(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Compute DUPR/skill bucket counts, shares, and fee/rate statistics."""
    total = len(records)
    by_bucket: dict[str, list[dict[str, Any]]] = {b: [] for b in SKILL_BUCKETS}
    for r in records:
        by_bucket.setdefault(r["skill_bucket"], []).append(r)

    rows = []
    for bucket in SKILL_BUCKETS:
        grp = by_bucket.get(bucket, [])
        cnt = len(grp)
        share_pct = round((cnt / total) * 100.0, 2) if total > 0 else 0.0
        metrics = compute_metric_pair(grp)
        rows.append({
            "skill_bucket": bucket,
            "count": cnt,
            "share_pct": share_pct,
            "fee_myr": metrics["fee_myr"],
            "rate_per_hour_myr": metrics["rate_per_hour_myr"],
        })
    return rows


def compute_histogram(
    records: list[dict[str, Any]],
    field: str,
    bands: list[tuple[str, Any]],
) -> dict[str, Any]:
    """Compute price band histogram counts and shares among priced records."""
    priced_vals = [r[field] for r in records if r[field] is not None]
    priced_total = len(priced_vals)
    bins = []
    for label, pred in bands:
        cnt = sum(1 for v in priced_vals if pred(v))
        share_pct = round((cnt / priced_total) * 100.0, 2) if priced_total > 0 else 0.0
        bins.append({
            "band": label,
            "count": cnt,
            "share_pct": share_pct,
        })
    return {
        "priced_count": priced_total,
        "unpriced_count": len(records) - priced_total,
        "bins": bins,
    }


def compute_group_breakdown(
    records: list[dict[str, Any]],
    key_fn: Any,
    ordered_keys: list[str] | None = None,
) -> list[dict[str, Any]]:
    """Group records by key_fn and compute count, share, and fee/rate stats."""
    total = len(records)
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in records:
        grouped[key_fn(r)].append(r)

    if ordered_keys is not None:
        keys = list(ordered_keys) + [k for k in sorted(grouped.keys()) if k not in ordered_keys]
    else:
        keys = sorted(grouped.keys(), key=lambda k: (-len(grouped[k]), k))

    out = []
    for k in keys:
        grp = grouped.get(k, [])
        if ordered_keys is None and not grp:
            continue
        cnt = len(grp)
        metrics = compute_metric_pair(grp)
        out.append({
            "label": k,
            "count": cnt,
            "share_pct": round((cnt / total) * 100.0, 2) if total > 0 else 0.0,
            "fee_myr": metrics["fee_myr"],
            "rate_per_hour_myr": metrics["rate_per_hour_myr"],
        })
    return out


def compute_venue_and_subarea_stats(records: list[dict[str, Any]]) -> dict[str, Any]:
    """Compute top sub_areas, top venues, and top clubs."""
    total = len(records)

    sub_groups: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    venue_groups: dict[tuple[str, str, str], list[dict[str, Any]]] = defaultdict(list)
    club_groups: dict[str, list[dict[str, Any]]] = defaultdict(list)

    for r in records:
        sub_groups[(r["sub_area"], r["area_region"])].append(r)
        venue_groups[(r["venue"], r["area_region"], r["sub_area"])].append(r)
        club_groups[r["club_name"]].append(r)

    top_sub_areas = []
    for (sub_area, area_region), grp in sorted(sub_groups.items(), key=lambda kv: (-len(kv[1]), kv[0][0])):
        metrics = compute_metric_pair(grp)
        top_sub_areas.append({
            "sub_area": sub_area,
            "area_region": area_region,
            "count": len(grp),
            "share_pct": round((len(grp) / total) * 100.0, 2) if total > 0 else 0.0,
            "fee_myr": metrics["fee_myr"],
            "rate_per_hour_myr": metrics["rate_per_hour_myr"],
        })

    top_venues = []
    for (venue, area_region, sub_area), grp in sorted(venue_groups.items(), key=lambda kv: (-len(kv[1]), kv[0][0])):
        metrics = compute_metric_pair(grp)
        top_venues.append({
            "venue": venue,
            "area_region": area_region,
            "sub_area": sub_area,
            "count": len(grp),
            "share_pct": round((len(grp) / total) * 100.0, 2) if total > 0 else 0.0,
            "fee_myr": metrics["fee_myr"],
            "rate_per_hour_myr": metrics["rate_per_hour_myr"],
        })

    top_clubs = []
    for club_name, grp in sorted(club_groups.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        metrics = compute_metric_pair(grp)
        top_clubs.append({
            "club_name": club_name,
            "count": len(grp),
            "share_pct": round((len(grp) / total) * 100.0, 2) if total > 0 else 0.0,
            "fee_myr": metrics["fee_myr"],
            "rate_per_hour_myr": metrics["rate_per_hour_myr"],
        })

    return {
        "top_sub_areas": top_sub_areas[:15],
        "top_venues": top_venues[:15],
        "top_clubs": top_clubs[:15],
    }


def compute_window_bundle(records: list[dict[str, Any]], label: str) -> dict[str, Any]:
    """Compute full analytics bundle for a cleanly separated window pool."""
    kl_records = [r for r in records if r["area_region"] == "KL City"]
    sel_records = [r for r in records if r["area_region"] == "Selangor / Klang Valley"]

    format_mentions = {
        "social": sum(1 for r in records if r["format_flags"]["social"]),
        "king_court": sum(1 for r in records if r["format_flags"]["king_court"]),
        "dupr_rated": sum(1 for r in records if r["format_flags"]["dupr_rated"]),
        "coaching_drill": sum(1 for r in records if r["format_flags"]["coaching_drill"]),
        "ladder": sum(1 for r in records if r["format_flags"]["ladder"]),
        "competitive": sum(1 for r in records if r["format_flags"]["competitive"]),
    }

    duration_stats = compute_numeric_stats(len(records), [r["duration_hours"] for r in records])
    non_coaching = [r for r in records if r["format_category"] != "Coaching / Drill"]

    return {
        "label": label,
        "record_count": len(records),
        "overall": compute_metric_pair(records),
        "non_coaching_open_play": compute_metric_pair(non_coaching),
        "duration_hours_stats": duration_stats,
        "by_region": {
            "KL City": compute_metric_pair(kl_records),
            "Selangor / Klang Valley": compute_metric_pair(sel_records),
        },
        "region_comparison": compute_group_breakdown(
            records, lambda r: r["area_region"], ordered_keys=REGIONS
        ),
        "dupr_distribution": compute_skill_distribution(records),
        "time_splits": {
            "day_type": compute_group_breakdown(
                records, lambda r: r["day_type"], ordered_keys=["Weekday", "Weekend", "Unknown"]
            ),
            "peak_vs_offpeak": compute_group_breakdown(
                records,
                lambda r: r["peak_type"],
                ordered_keys=["Peak (After 6pm / Weekend)", "Off-Peak (Weekday <6pm)", "Unknown"],
            ),
        },
        "format_splits": {
            "primary_format": compute_group_breakdown(
                records, lambda r: r["format_category"], ordered_keys=["Social", "King Court", "DUPR-Rated", "Coaching / Drill"]
            ),
            "format_mentions": format_mentions,
        },
        "price_bands": {
            "fee_myr": compute_histogram(records, "fee_myr", SESSION_PRICE_BANDS),
            "rate_per_hour_myr": compute_histogram(records, "rate_per_hour_myr", HOURLY_RATE_BANDS),
        },
        "geography_and_venues": compute_venue_and_subarea_stats(records),
    }


def analyze_dataset(raw_payload: Any, input_path: Path) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    """Load raw records, normalize, strictly separate windows, and compute all stats."""
    raw_metadata: dict[str, Any] = {}
    if isinstance(raw_payload, list):
        raw_list = raw_payload
    elif isinstance(raw_payload, dict):
        raw_metadata = {k: v for k, v in raw_payload.items() if k not in {"meets", "records", "data"}}
        raw_list = raw_payload.get("meets") or raw_payload.get("records") or raw_payload.get("data") or []
    else:
        raise ValueError(f"Unsupported JSON root type in {input_path}: {type(raw_payload).__name__}")

    normalized = [normalize_record(r) for r in raw_list if isinstance(r, dict)]

    # Deduplicate defensively by canonical URL while preserving order
    seen_urls: set[str] = set()
    records: list[dict[str, Any]] = []
    for rec in normalized:
        key = rec["url"] or rec["meet_code"]
        if key and key in seen_urls:
            continue
        if key:
            seen_urls.add(key)
        records.append(rec)

    # Sort deterministically: date_iso asc, start_hour_24 asc, meet_code asc
    records.sort(key=lambda r: (
        r["date_iso"] or "9999-99-99",
        r["start_hour_24"] if r["start_hour_24"] is not None else 99.0,
        r["meet_code"],
    ))

    # Strict Window Separation
    primary_records = [r for r in records if r["window_bucket"] == "target_4day"]
    benchmark_records = [
        r for r in records if r["window_bucket"] in {"benchmark_upcoming", "benchmark_recent"}
    ]
    benchmark_upcoming = [r for r in records if r["window_bucket"] == "benchmark_upcoming"]
    benchmark_recent = [r for r in records if r["window_bucket"] == "benchmark_recent"]
    undated_records = [r for r in records if r["window_bucket"] == "undated"]

    window_counts = dict(Counter(r["window_bucket"] for r in records))
    region_counts = dict(Counter(r["area_region"] for r in records))

    summary_stats = {
        "schema_version": "1.0.0",
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source_file": str(input_path.as_posix()),
        "primary_window_dates": {
            "start": PRIMARY_START_DATE,
            "end": PRIMARY_END_DATE,
            "label": "Thu Dec 17 – Sun Dec 20, 2026",
        },
        "collection_overview": {
            "total_records": len(records),
            "primary_target_4day_count": len(primary_records),
            "benchmark_pool_count": len(benchmark_records),
            "benchmark_upcoming_count": len(benchmark_upcoming),
            "benchmark_recent_count": len(benchmark_recent),
            "undated_count": len(undated_records),
            "window_bucket_counts": window_counts,
            "region_counts": region_counts,
            "collector_metadata": raw_metadata,
        },
        "windows": {
            "target_4day": compute_window_bundle(
                primary_records, "Primary Window (Thu Dec 17 – Sun Dec 20, 2026)"
            ),
            "benchmark": compute_window_bundle(
                benchmark_records, "Benchmark Pool (Upcoming + Recent KL Meets)"
            ),
            "benchmark_upcoming": compute_window_bundle(
                benchmark_upcoming, "Benchmark Sub-Pool: Upcoming (> Dec 20, 2026)"
            ),
            "benchmark_recent": compute_window_bundle(
                benchmark_recent, "Benchmark Sub-Pool: Recent / Ended"
            ),
            "all_collected": compute_window_bundle(
                records, "Supplementary Combined All-Collected Pool"
            ),
        },
    }
    return summary_stats, records


def fmt_num(val: float | None, prefix: str = "") -> str:
    if val is None:
        return "—"
    return f"{prefix}{val:.2f}"


def fmt_stats_row(label: str, stats: dict[str, Any], prefix: str = "MYR ") -> str:
    return (
        f"| {label} | {stats['count']} | {stats['priced_count']} | "
        f"{fmt_num(stats['median'], prefix)} | {fmt_num(stats['mean'], prefix)} | "
        f"{fmt_num(stats['p25'], prefix)}–{fmt_num(stats['p75'], prefix)} | "
        f"{fmt_num(stats['min'], prefix)}–{fmt_num(stats['max'], prefix)} |"
    )


def md_escape(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ").strip()


def render_window_markdown_section(
    bundle: dict[str, Any],
    section_heading: str,
    empty_note: str,
) -> list[str]:
    lines: list[str] = [f"## {section_heading}", ""]
    n = bundle["record_count"]
    if n == 0:
        lines.append(f"> **No records in this window.** {empty_note}")
        lines.append("")
        return lines

    ov = bundle["overall"]
    kl = bundle["by_region"]["KL City"]
    sel = bundle["by_region"]["Selangor / Klang Valley"]

    lines.extend([
        "### Pricing Summary (MYR/session & MYR/hour)",
        "",
        "| Segment | Meets | Priced | Median | Mean | P25–P75 | Min–Max |",
        "|---|---:|---:|---:|---:|---:|---:|",
        fmt_stats_row("**Overall — MYR / Session**", ov["fee_myr"]),
        fmt_stats_row("KL City — MYR / Session", kl["fee_myr"]),
        fmt_stats_row("Selangor / KV — MYR / Session", sel["fee_myr"]),
        fmt_stats_row("**Overall — MYR / Hour**", ov["rate_per_hour_myr"]),
        fmt_stats_row("KL City — MYR / Hour", kl["rate_per_hour_myr"]),
        fmt_stats_row("Selangor / KV — MYR / Hour", sel["rate_per_hour_myr"]),
        "",
    ])

    dur = bundle["duration_hours_stats"]
    non_coach = bundle.get("non_coaching_open_play", {})
    nc_fee = non_coach.get("fee_myr", {})
    nc_rate = non_coach.get("rate_per_hour_myr", {})
    lines.append(
        f"- **Session Duration**: {dur['priced_count']}/{dur['count']} meets with parsed duration — "
        f"Median `{fmt_num(dur['median'])} hrs`, Mean `{fmt_num(dur['mean'])} hrs` "
        f"(Range `{fmt_num(dur['min'])}–{fmt_num(dur['max'])} hrs`)."
    )
    if nc_fee.get("count", 0) < n and nc_fee.get("priced_count", 0) > 0:
        lines.append(
            f"- **Excluding 1-to-1 / Private Coaching (`n = {nc_fee['count']}` open-play / group meets)**: "
            f"Median `{fmt_num(nc_fee['median'], 'MYR ')}/sess` (Mean `{fmt_num(nc_fee['mean'], 'MYR ')}`), "
            f"Median `{fmt_num(nc_rate.get('median'), 'MYR ')}/hr` (Mean `{fmt_num(nc_rate.get('mean'), 'MYR ')}/hr`)."
        )
    lines.append("")

    # Price Bands
    fee_hist = bundle["price_bands"]["fee_myr"]
    rate_hist = bundle["price_bands"]["rate_per_hour_myr"]
    lines.extend([
        "### Price Band Distributions",
        "",
        f"**MYR / Session Bands** (n = {fee_hist['priced_count']} priced, {fee_hist['unpriced_count']} unpriced):",
        "",
        "| Band (MYR/session) | Count | Share (%) |",
        "|---|---:|---:|",
    ])
    for b in fee_hist["bins"]:
        lines.append(f"| {b['band']} | {b['count']} | {b['share_pct']:.2f}% |")
    lines.append("")

    lines.extend([
        f"**MYR / Hour Bands** (n = {rate_hist['priced_count']} priced, {rate_hist['unpriced_count']} unpriced):",
        "",
        "| Band (MYR/hr) | Count | Share (%) |",
        "|---|---:|---:|",
    ])
    for b in rate_hist["bins"]:
        lines.append(f"| {b['band']} | {b['count']} | {b['share_pct']:.2f}% |")
    lines.append("")

    # DUPR Distribution
    lines.extend([
        "### DUPR / Skill Tier Distribution",
        "",
        "| Skill Bucket | Count | Share (%) | Priced | Median MYR/sess | Mean MYR/sess | Median MYR/hr | Mean MYR/hr |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ])
    for row in bundle["dupr_distribution"]:
        f_st = row["fee_myr"]
        r_st = row["rate_per_hour_myr"]
        lines.append(
            f"| {row['skill_bucket']} | {row['count']} | {row['share_pct']:.2f}% | {f_st['priced_count']} | "
            f"{fmt_num(f_st['median'], 'MYR ')} | {fmt_num(f_st['mean'], 'MYR ')} | "
            f"{fmt_num(r_st['median'], 'MYR ')} | {fmt_num(r_st['mean'], 'MYR ')} |"
        )
    lines.append("")

    # Time & Format Splits
    lines.extend([
        "### Time & Format Splits",
        "",
        "| Dimension / Segment | Count | Share (%) | Median MYR/sess | Mean MYR/sess | Median MYR/hr | Mean MYR/hr |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ])
    for row in bundle["time_splits"]["day_type"]:
        if row["count"] == 0 and row["label"] == "Unknown":
            continue
        lines.append(
            f"| Day: {row['label']} | {row['count']} | {row['share_pct']:.2f}% | "
            f"{fmt_num(row['fee_myr']['median'], 'MYR ')} | {fmt_num(row['fee_myr']['mean'], 'MYR ')} | "
            f"{fmt_num(row['rate_per_hour_myr']['median'], 'MYR ')} | {fmt_num(row['rate_per_hour_myr']['mean'], 'MYR ')} |"
        )
    for row in bundle["time_splits"]["peak_vs_offpeak"]:
        if row["count"] == 0 and row["label"] == "Unknown":
            continue
        lines.append(
            f"| Window: {row['label']} | {row['count']} | {row['share_pct']:.2f}% | "
            f"{fmt_num(row['fee_myr']['median'], 'MYR ')} | {fmt_num(row['fee_myr']['mean'], 'MYR ')} | "
            f"{fmt_num(row['rate_per_hour_myr']['median'], 'MYR ')} | {fmt_num(row['rate_per_hour_myr']['mean'], 'MYR ')} |"
        )
    for row in bundle["format_splits"]["primary_format"]:
        lines.append(
            f"| Format: {row['label']} | {row['count']} | {row['share_pct']:.2f}% | "
            f"{fmt_num(row['fee_myr']['median'], 'MYR ')} | {fmt_num(row['fee_myr']['mean'], 'MYR ')} | "
            f"{fmt_num(row['rate_per_hour_myr']['median'], 'MYR ')} | {fmt_num(row['rate_per_hour_myr']['mean'], 'MYR ')} |"
        )
    fm = bundle["format_splits"]["format_mentions"]
    lines.extend([
        "",
        f"*Format tag mentions (non-exclusive)*: Social `{fm['social']}`, King Court `{fm['king_court']}`, "
        f"DUPR-Rated `{fm['dupr_rated']}`, Coaching/Drill `{fm['coaching_drill']}`, "
        f"Ladder `{fm['ladder']}`, Competitive/Challenge `{fm['competitive']}`.",
        "",
    ])

    # Geography & Venue concentration
    geo = bundle["geography_and_venues"]
    lines.extend([
        "### Geography & Venue Concentration",
        "",
        "**Top Sub-Areas:**",
        "",
        "| Sub-Area | Region | Meets | Share (%) | Median MYR/sess | Median MYR/hr |",
        "|---|---|---:|---:|---:|---:|",
    ])
    for item in geo["top_sub_areas"][:10]:
        lines.append(
            f"| {md_escape(item['sub_area'])} | {item['area_region']} | {item['count']} | "
            f"{item['share_pct']:.2f}% | {fmt_num(item['fee_myr']['median'], 'MYR ')} | "
            f"{fmt_num(item['rate_per_hour_myr']['median'], 'MYR ')} |"
        )
    lines.append("")

    lines.extend([
        "**Top Venues:**",
        "",
        "| Venue | Sub-Area | Region | Meets | Share (%) | Median MYR/sess | Median MYR/hr |",
        "|---|---|---|---:|---:|---:|---:|",
    ])
    for item in geo["top_venues"][:10]:
        lines.append(
            f"| {md_escape(item['venue'])} | {md_escape(item['sub_area'])} | {item['area_region']} | "
            f"{item['count']} | {item['share_pct']:.2f}% | {fmt_num(item['fee_myr']['median'], 'MYR ')} | "
            f"{fmt_num(item['rate_per_hour_myr']['median'], 'MYR ')} |"
        )
    lines.append("")
    return lines


def generate_markdown_report(summary: dict[str, Any], records: list[dict[str, Any]]) -> str:
    """Generate the Executive Markdown Report strictly matching summary_stats.json."""
    ov = summary["collection_overview"]
    w_primary = summary["windows"]["target_4day"]
    w_bench = summary["windows"]["benchmark"]
    w_all = summary["windows"]["all_collected"]

    primary_records = [r for r in records if r["window_bucket"] == "target_4day"]

    lines: list[str] = [
        "# Greater KL & Klang Valley Reclub Pickleball Market Report",
        "",
        f"- **Generated (UTC)**: `{summary['generated_at']}`",
        f"- **Primary Target Window**: **Thu Dec 17 – Sun Dec 20, 2026** (`target_4day`, active / non-ended meets only)",
        f"- **Total Collected Greater KL Meets**: **{ov['total_records']}** "
        f"(Primary Dec 17–20: **{ov['primary_target_4day_count']}** | "
        f"Benchmark Pool: **{ov['benchmark_pool_count']}** "
        f"[{ov['benchmark_upcoming_count']} upcoming, {ov['benchmark_recent_count']} recent/ended] | "
        f"Undated: **{ov['undated_count']}**)",
        "",
        "## 1. Executive Summary",
        "",
    ]

    p_fee = w_primary["overall"]["fee_myr"]
    p_rate = w_primary["overall"]["rate_per_hour_myr"]
    b_fee = w_bench["overall"]["fee_myr"]
    b_rate = w_bench["overall"]["rate_per_hour_myr"]

    if w_primary["record_count"] > 0:
        lines.append(
            f"- **Primary 4-Day Window (Dec 17–20, 2026)**: Discovered **{w_primary['record_count']}** active public meets "
            f"({w_primary['by_region']['KL City']['fee_myr']['count']} in KL City, "
            f"{w_primary['by_region']['Selangor / Klang Valley']['fee_myr']['count']} in Selangor / Klang Valley). "
            f"Across {p_fee['priced_count']} priced sessions, median fee is **{fmt_num(p_fee['median'], 'MYR ')}** "
            f"(mean **{fmt_num(p_fee['mean'], 'MYR ')}**, IQR `{fmt_num(p_fee['p25'], 'MYR ')}–{fmt_num(p_fee['p75'], 'MYR ')}`), "
            f"and across {p_rate['priced_count']} hourly-normalized sessions, median hourly rate is **{fmt_num(p_rate['median'], 'MYR ')}/hr** "
            f"(mean **{fmt_num(p_rate['mean'], 'MYR ')}/hr**)."
        )
    else:
        lines.append(
            "- **Primary 4-Day Window (Dec 17–20, 2026)**: **0** active public meets were indexed on public web endpoints for this exact 4-day window "
            "(see Section 2 caveats on Reclub public-web vs mobile-app visibility). Refer to the Benchmark Pool below for verified Greater KL pricing norms."
        )

    if w_bench["record_count"] > 0:
        lines.append(
            f"- **Benchmark Pool (Upcoming > Dec 20 + Recent/Ended KL Meets)**: **{w_bench['record_count']}** verified meets "
            f"({w_bench['by_region']['KL City']['fee_myr']['count']} KL City, "
            f"{w_bench['by_region']['Selangor / Klang Valley']['fee_myr']['count']} Selangor / Klang Valley). "
            f"Median session fee is **{fmt_num(b_fee['median'], 'MYR ')}** (mean **{fmt_num(b_fee['mean'], 'MYR ')}**, "
            f"IQR `{fmt_num(b_fee['p25'], 'MYR ')}–{fmt_num(b_fee['p75'], 'MYR ')}`), "
            f"and median normalized rate is **{fmt_num(b_rate['median'], 'MYR ')}/hr** "
            f"(mean **{fmt_num(b_rate['mean'], 'MYR ')}/hr**)."
        )

    lines.extend([
        "",
        "## 2. Methodology & Reclub Public-Web Coverage Caveats",
        "",
        "- **Discovery & Extraction**: Public Reclub Malaysia community hubs (`/communities/my/kuala-lumpur`, `/communities/my/selangor`, district hubs; note legacy `/col/kuala-lumpur-pickleball` returns 404), 730+ public club pages (`reclub.co/clubs/@...`), and individual public meet pages (`reclub.co/m/...`) were fetched over standard HTTP (`__NUXT_DATA__` SSR JSON + HTML fallbacks) without bypassing authentication or anti-bot gates.",
        "- **Public-Web vs. Mobile-App Visibility Caveat**: Reclub hosts many private/club-only sessions and live real-time meet feeds inside its authenticated mobile app API that are **not** exposed on unauthenticated HTML pages or search engines. Consequently, the public-web sample represents openly discoverable public meets rather than 100% of private club inventory across Greater KL.",
        "- **Strict Window Separation**: Ended meets (`is_ended = true`) and dates outside `2026-12-17` to `2026-12-20` are **never** mixed into Primary `target_4day` metrics. They are quarantined into the separate Benchmark Pool (`benchmark_upcoming` + `benchmark_recent`).",
        "- **Pricing & Hourly Normalization**: Flat session fee (`fee_myr`) is paired with parsed session duration (`duration_hours`) to compute `rate_per_hour_myr = round(fee_myr / duration_hours, 2)` so 2-hour, 2.5-hour, and 3-hour games are compared fairly on an apples-to-apples MYR/hour basis. Percentiles (`P25`, `Median`, `P75`) use linear interpolation on sorted priced values.",
        "- **Geography Guardrail**: Only Greater KL / Klang Valley venues (`KL City` and `Selangor / Klang Valley`) are retained; out-of-region Malaysian/Singaporean listings are excluded upstream.",
        "",
    ])

    # Primary Window Complete Table
    lines.extend([
        "## 3. Primary Window Meet Roster (Thu Dec 17 – Sun Dec 20, 2026)",
        "",
    ])
    if primary_records:
        lines.extend([
            f"All **{len(primary_records)}** active public Greater KL meets discovered for Dec 17–20, 2026:",
            "",
            "| Date | Time | Meet Title & Link | Region / Sub-Area | Venue | Skill Bucket | Dur (hr) | Fee (MYR) | MYR/hr |",
            "|---|---|---|---|---|---|---:|---:|---:|",
        ])
        for r in primary_records:
            link_md = f"[{md_escape(r['title'])}]({r['url']})" if r["url"] else md_escape(r["title"])
            date_disp = f"{r['date_iso']} ({r['weekday'][:3]})" if r["weekday"] else r["date_iso"]
            lines.append(
                f"| {date_disp} | {md_escape(r['time_display'] or '—')} | {link_md} | "
                f"{r['area_region']} — {md_escape(r['sub_area'])} | {md_escape(r['venue'])} | "
                f"{r['skill_bucket']} | {fmt_num(r['duration_hours'])} | "
                f"{fmt_num(r['fee_myr'])} | {fmt_num(r['rate_per_hour_myr'])} |"
            )
        lines.append("")
    else:
        lines.extend([
            "> No active public meets with dates in `2026-12-17`..`2026-12-20` were found in the public-web crawl.",
            "",
        ])

    # Primary Analytics Section
    lines.extend(
        render_window_markdown_section(
            w_primary,
            "4. Primary Window Analytics (Dec 17–20, 2026)",
            "Primary window has 0 meets; see Benchmark Pool in Section 5 for pricing, DUPR, and venue structure.",
        )
    )

    # Benchmark Pool Analytics Section
    lines.extend(
        render_window_markdown_section(
            w_bench,
            "5. Benchmark Pool Analytics (Upcoming > Dec 20 + Recent/Ended KL Meets)",
            "No benchmark meets available.",
        )
    )

    # Benchmark Sub-pools comparison
    w_up = summary["windows"]["benchmark_upcoming"]
    w_rec = summary["windows"]["benchmark_recent"]
    if w_up["record_count"] > 0 or w_rec["record_count"] > 0:
        lines.extend([
            "### Benchmark Sub-Pool Breakdown (Upcoming vs. Recent/Ended)",
            "",
            "| Sub-Pool | Meets | Priced (Sess) | Median MYR/sess | Mean MYR/sess | Median MYR/hr | Mean MYR/hr |",
            "|---|---:|---:|---:|---:|---:|---:|",
            f"| Benchmark Upcoming (> Dec 20) | {w_up['record_count']} | {w_up['overall']['fee_myr']['priced_count']} | "
            f"{fmt_num(w_up['overall']['fee_myr']['median'], 'MYR ')} | {fmt_num(w_up['overall']['fee_myr']['mean'], 'MYR ')} | "
            f"{fmt_num(w_up['overall']['rate_per_hour_myr']['median'], 'MYR ')} | {fmt_num(w_up['overall']['rate_per_hour_myr']['mean'], 'MYR ')} |",
            f"| Benchmark Recent / Ended | {w_rec['record_count']} | {w_rec['overall']['fee_myr']['priced_count']} | "
            f"{fmt_num(w_rec['overall']['fee_myr']['median'], 'MYR ')} | {fmt_num(w_rec['overall']['fee_myr']['mean'], 'MYR ')} | "
            f"{fmt_num(w_rec['overall']['rate_per_hour_myr']['median'], 'MYR ')} | {fmt_num(w_rec['overall']['rate_per_hour_myr']['mean'], 'MYR ')} |",
            "",
        ])

    # Supplementary Combined All-Collected Section
    lines.extend([
        "## 6. Supplementary Combined All-Collected Summary",
        "",
        "*Note: This supplementary table combines Primary + Benchmark + Undated records strictly for aggregate reference; always rely on Sections 3–5 for window-separated analysis.*",
        "",
        "| Segment | Meets | Priced | Median | Mean | P25–P75 | Min–Max |",
        "|---|---:|---:|---:|---:|---:|---:|",
        fmt_stats_row("All Collected — MYR / Session", w_all["overall"]["fee_myr"]),
        fmt_stats_row("All Collected — MYR / Hour", w_all["overall"]["rate_per_hour_myr"]),
        "",
    ])

    return "\n".join(lines)


def safe_json_for_html(obj: Any) -> str:
    """Serialize object to JSON safe for embedding inside an HTML <script> tag."""
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")


def generate_dashboard_html(summary: dict[str, Any], records: list[dict[str, Any]]) -> str:
    """Generate a 100%-offline self-contained interactive HTML dashboard."""
    slim_records = [
        {
            "meet_code": r["meet_code"],
            "url": r["url"],
            "title": r["title"],
            "window_bucket": r["window_bucket"],
            "pool_group": r["pool_group"],
            "is_ended": r["is_ended"],
            "date_iso": r["date_iso"],
            "weekday": r["weekday"],
            "time_display": r["time_display"],
            "day_type": r["day_type"],
            "peak_type": r["peak_type"],
            "area_region": r["area_region"],
            "sub_area": r["sub_area"],
            "venue": r["venue"],
            "club_name": r["club_name"],
            "fee_myr": r["fee_myr"],
            "duration_hours": r["duration_hours"],
            "rate_per_hour_myr": r["rate_per_hour_myr"],
            "skill_bucket": r["skill_bucket"],
            "format_category": r["format_category"],
        }
        for r in records
    ]

    records_json = safe_json_for_html(slim_records)
    summary_json = safe_json_for_html({
        "generated_at": summary["generated_at"],
        "primary_window_dates": summary["primary_window_dates"],
        "collection_overview": summary["collection_overview"],
    })
    skill_order_json = safe_json_for_html(SKILL_BUCKETS)

    generated_escaped = html.escape(summary["generated_at"])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Greater KL Reclub Pickleball Market Intelligence</title>
<style>
  :root {{
    --bg: #0b1120;
    --panel: #111827;
    --panel-alt: #172033;
    --border: #243047;
    --text: #e5e7eb;
    --muted: #94a3b8;
    --accent: #10b981;
    --accent-2: #38bdf8;
    --accent-3: #f59e0b;
    --accent-4: #a78bfa;
    --danger: #f43f5e;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, Arial, sans-serif;
    background: var(--bg);
    color: var(--text);
    line-height: 1.45;
  }}
  .container {{
    max-width: 1380px;
    margin: 0 auto;
    padding: 20px 24px 48px;
  }}
  header {{
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: flex-end;
    gap: 16px;
    border-bottom: 1px solid var(--border);
    padding-bottom: 16px;
    margin-bottom: 20px;
  }}
  h1 {{
    margin: 0;
    font-size: 1.55rem;
    font-weight: 700;
    letter-spacing: -0.02em;
  }}
  .subtitle {{
    color: var(--muted);
    font-size: 0.88rem;
    margin-top: 4px;
  }}
  .controls {{
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    align-items: center;
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 12px 16px;
    margin-bottom: 20px;
  }}
  .control-group {{
    display: flex;
    flex-direction: column;
    gap: 4px;
  }}
  .control-group label {{
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--muted);
    font-weight: 600;
  }}
  .btn-group {{
    display: inline-flex;
    background: var(--bg);
    border: 1px solid var(--border);
    border-radius: 8px;
    overflow: hidden;
  }}
  .seg-btn {{
    background: transparent;
    color: var(--muted);
    border: none;
    padding: 7px 12px;
    font-size: 0.82rem;
    font-weight: 600;
    cursor: pointer;
    transition: background 0.15s, color 0.15s;
  }}
  .seg-btn:hover {{
    color: var(--text);
    background: rgba(255,255,255,0.04);
  }}
  .seg-btn.active {{
    background: var(--accent);
    color: #052e16;
  }}
  .seg-btn.active-blue {{
    background: var(--accent-2);
    color: #082f49;
  }}
  input[type="search"], select {{
    background: var(--bg);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 7px 11px;
    font-size: 0.85rem;
    outline: none;
  }}
  input[type="search"]:focus, select:focus {{
    border-color: var(--accent-2);
  }}
  .kpi-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 14px;
    margin-bottom: 20px;
  }}
  .kpi-card {{
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 14px 16px;
  }}
  .kpi-label {{
    font-size: 0.74rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--muted);
    font-weight: 600;
  }}
  .kpi-value {{
    font-size: 1.6rem;
    font-weight: 700;
    margin: 6px 0 4px;
    color: #f8fafc;
  }}
  .kpi-sub {{
    font-size: 0.8rem;
    color: var(--muted);
  }}
  .charts-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(380px, 1fr));
    gap: 16px;
    margin-bottom: 22px;
  }}
  .chart-card {{
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 16px;
  }}
  .chart-title {{
    font-size: 0.95rem;
    font-weight: 600;
    margin: 0 0 10px;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}
  .chart-sub {{
    font-size: 0.76rem;
    color: var(--muted);
    font-weight: 400;
  }}
  .table-card {{
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 16px;
    overflow: hidden;
  }}
  .table-header {{
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    margin-bottom: 12px;
  }}
  .table-wrap {{
    overflow-x: auto;
    max-height: 540px;
    overflow-y: auto;
  }}
  table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 0.83rem;
  }}
  th, td {{
    padding: 9px 10px;
    text-align: left;
    border-bottom: 1px solid var(--border);
    vertical-align: top;
  }}
  th {{
    position: sticky;
    top: 0;
    background: var(--panel-alt);
    color: var(--muted);
    font-weight: 600;
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    cursor: pointer;
    user-select: none;
    white-space: nowrap;
  }}
  th:hover {{ color: var(--text); }}
  tr:hover td {{ background: rgba(255,255,255,0.025); }}
  a.meet-link {{
    color: var(--accent-2);
    text-decoration: none;
    font-weight: 600;
  }}
  a.meet-link:hover {{ text-decoration: underline; }}
  .badge {{
    display: inline-block;
    padding: 2px 7px;
    border-radius: 999px;
    font-size: 0.72rem;
    font-weight: 600;
    white-space: nowrap;
  }}
  .b-primary {{ background: rgba(16,185,129,0.16); color: #34d399; }}
  .b-upcoming {{ background: rgba(56,189,248,0.16); color: #7dd3fc; }}
  .b-recent {{ background: rgba(167,139,250,0.16); color: #c4b5fd; }}
  .b-undated {{ background: rgba(148,163,184,0.16); color: #cbd5e1; }}
  .empty-banner {{
    padding: 18px;
    text-align: center;
    color: var(--muted);
    background: var(--panel-alt);
    border-radius: 8px;
    font-size: 0.88rem;
  }}
  .num {{ text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }}
</style>
</head>
<body>
<div class="container">
  <header>
    <div>
      <h1>Greater KL &amp; Klang Valley Reclub Pickleball Market Intelligence</h1>
      <div class="subtitle">100% Offline Analytics Dashboard &bull; Generated {generated_escaped} &bull; Primary Window: Thu Dec 17 – Sun Dec 20, 2026</div>
    </div>
    <div id="overview-pill" class="subtitle"></div>
  </header>

  <section class="controls" aria-label="Dashboard Filters">
    <div class="control-group">
      <label>Window Pool</label>
      <div class="btn-group" id="window-filter">
        <button type="button" class="seg-btn active" data-window="target_4day">Dec 17–20 Primary</button>
        <button type="button" class="seg-btn" data-window="benchmark">Benchmark Pool</button>
        <button type="button" class="seg-btn" data-window="all">All Collected</button>
      </div>
    </div>
    <div class="control-group">
      <label>Area / Region</label>
      <div class="btn-group" id="area-filter">
        <button type="button" class="seg-btn active-blue" data-area="all">All Klang Valley</button>
        <button type="button" class="seg-btn" data-area="KL City">KL City</button>
        <button type="button" class="seg-btn" data-area="Selangor / Klang Valley">Selangor / KV</button>
      </div>
    </div>
    <div class="control-group">
      <label>Skill Tier</label>
      <select id="skill-filter">
        <option value="all">All Skill Tiers</option>
      </select>
    </div>
    <div class="control-group" style="flex:1; min-width:200px;">
      <label>Search Meets / Venues / Sub-Areas</label>
      <input type="search" id="search-input" placeholder="Filter by title, venue, sub-area, or code..." />
    </div>
  </section>

  <section class="kpi-grid" id="kpi-grid"></section>

  <section class="charts-grid">
    <div class="chart-card">
      <div class="chart-title">MYR / Session Price Bands <span class="chart-sub" id="session-chart-sub"></span></div>
      <div id="chart-session-bands"></div>
    </div>
    <div class="chart-card">
      <div class="chart-title">MYR / Hour Rate Bands <span class="chart-sub" id="hourly-chart-sub"></span></div>
      <div id="chart-hourly-bands"></div>
    </div>
    <div class="chart-card">
      <div class="chart-title">DUPR / Skill Distribution <span class="chart-sub" id="dupr-chart-sub"></span></div>
      <div id="chart-dupr"></div>
    </div>
    <div class="chart-card">
      <div class="chart-title">KL City vs Selangor Comparison <span class="chart-sub" id="region-chart-sub"></span></div>
      <div id="chart-region"></div>
    </div>
  </section>

  <section class="table-card">
    <div class="table-header">
      <div>
        <strong style="font-size:1rem;">Discovered Public Meets</strong>
        <span class="subtitle" id="table-count-label" style="margin-left:10px;"></span>
      </div>
      <div class="subtitle">Click any column header to sort</div>
    </div>
    <div class="table-wrap">
      <table>
        <thead>
          <tr>
            <th data-sort="date_iso">Date &#x21D5;</th>
            <th data-sort="title">Meet Title &#x21D5;</th>
            <th data-sort="window_bucket">Window &#x21D5;</th>
            <th data-sort="area_region">Area / Sub-Area &#x21D5;</th>
            <th data-sort="venue">Venue &#x21D5;</th>
            <th data-sort="skill_bucket">Skill Tier &#x21D5;</th>
            <th data-sort="format_category">Format &#x21D5;</th>
            <th data-sort="duration_hours" class="num">Hrs &#x21D5;</th>
            <th data-sort="fee_myr" class="num">MYR &#x21D5;</th>
            <th data-sort="rate_per_hour_myr" class="num">MYR/hr &#x21D5;</th>
          </tr>
        </thead>
        <tbody id="meets-tbody"></tbody>
      </table>
    </div>
  </section>
</div>

<script id="meets-data" type="application/json">{records_json}</script>
<script id="summary-meta" type="application/json">{summary_json}</script>
<script>
(function() {{
  const MEETS = JSON.parse(document.getElementById("meets-data").textContent);
  const META = JSON.parse(document.getElementById("summary-meta").textContent);
  const SKILL_BUCKETS = {skill_order_json};

  const SESSION_BANDS = [
    {{ label: "<20", fn: v => v < 20 }},
    {{ label: "20-24", fn: v => v >= 20 && v < 25 }},
    {{ label: "25-29", fn: v => v >= 25 && v < 30 }},
    {{ label: "30-34", fn: v => v >= 30 && v < 35 }},
    {{ label: "35-39", fn: v => v >= 35 && v < 40 }},
    {{ label: "40+", fn: v => v >= 40 }}
  ];

  const HOURLY_BANDS = [
    {{ label: "<8", fn: v => v < 8 }},
    {{ label: "8-10", fn: v => v >= 8 && v < 10 }},
    {{ label: "10-12", fn: v => v >= 10 && v < 12 }},
    {{ label: "12-15", fn: v => v >= 12 && v < 15 }},
    {{ label: "15+", fn: v => v >= 15 }}
  ];

  const state = {{
    windowFilter: "target_4day",
    areaFilter: "all",
    skillFilter: "all",
    search: "",
    sortKey: "date_iso",
    sortDir: "asc"
  }};

  // Populate overview pill & skill select
  const ov = META.collection_overview;
  document.getElementById("overview-pill").textContent =
    `Total: ${{ov.total_records}} meets (${{ov.primary_target_4day_count}} Primary | ${{ov.benchmark_pool_count}} Benchmark | ${{ov.undated_count}} Undated)`;

  const skillSelect = document.getElementById("skill-filter");
  SKILL_BUCKETS.forEach(b => {{
    const opt = document.createElement("option");
    opt.value = b;
    opt.textContent = b;
    skillSelect.appendChild(opt);
  }});

  // Default to Benchmark if Primary has 0 records so initial view is still informative?
  // Keep Dec 17-20 Primary selected by default per strict window visibility, unless empty? No, always honor Primary first and show clear badge/notice!

  function round2(n) {{
    return Math.round((n + Number.EPSILON) * 100) / 100;
  }}

  function linearPercentile(sortedVals, q) {{
    const n = sortedVals.length;
    if (n === 0) return null;
    if (n === 1) return sortedVals[0];
    const pos = q * (n - 1);
    const lo = Math.floor(pos);
    const hi = Math.ceil(pos);
    if (lo === hi) return sortedVals[lo];
    const frac = pos - lo;
    return sortedVals[lo] * (1 - frac) + sortedVals[hi] * frac;
  }}

  function computeStats(records, field) {{
    const vals = records
      .map(r => r[field])
      .filter(v => typeof v === "number" && Number.isFinite(v))
      .sort((a, b) => a - b);
    const count = records.length;
    const pricedCount = vals.length;
    if (pricedCount === 0) {{
      return {{ count, priced_count: 0, mean: null, median: null, p25: null, p75: null, min: null, max: null }};
    }}
    const sum = vals.reduce((acc, v) => acc + v, 0);
    return {{
      count,
      priced_count: pricedCount,
      mean: round2(sum / pricedCount),
      median: round2(linearPercentile(vals, 0.50)),
      p25: round2(linearPercentile(vals, 0.25)),
      p75: round2(linearPercentile(vals, 0.75)),
      min: round2(vals[0]),
      max: round2(vals[pricedCount - 1])
    }};
  }}

  function fmt(v, prefix = "") {{
    return v === null || v === undefined ? "—" : prefix + v.toFixed(2);
  }}

  function esc(str) {{
    return String(str ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }}

  function getWindowFiltered() {{
    return MEETS.filter(r => {{
      if (state.windowFilter === "target_4day") return r.window_bucket === "target_4day";
      if (state.windowFilter === "benchmark") return r.window_bucket === "benchmark_upcoming" || r.window_bucket === "benchmark_recent";
      return true;
    }});
  }}

  function getFiltered() {{
    const q = state.search.trim().toLowerCase();
    return getWindowFiltered().filter(r => {{
      if (state.areaFilter !== "all" && r.area_region !== state.areaFilter) return false;
      if (state.skillFilter !== "all" && r.skill_bucket !== state.skillFilter) return false;
      if (q) {{
        const hay = `${{r.title}} ${{r.venue}} ${{r.sub_area}} ${{r.club_name}} ${{r.meet_code}} ${{r.skill_bucket}}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }}
      return true;
    }});
  }}

  function renderKPIs(filtered) {{
    const fee = computeStats(filtered, "fee_myr");
    const rate = computeStats(filtered, "rate_per_hour_myr");
    const dur = computeStats(filtered, "duration_hours");

    const cards = [
      {{
        label: "Filtered Meets",
        value: `${{filtered.length}}`,
        sub: `Priced: ${{fee.priced_count}} session / ${{rate.priced_count}} hourly`
      }},
      {{
        label: "Median MYR / Session",
        value: fmt(fee.median, "MYR "),
        sub: `Mean: ${{fmt(fee.mean, "MYR ")}} &bull; P25–P75: ${{fmt(fee.p25)}}–${{fmt(fee.p75)}}`
      }},
      {{
        label: "Median MYR / Hour",
        value: fmt(rate.median, "MYR "),
        sub: `Mean: ${{fmt(rate.mean, "MYR ")}} &bull; P25–P75: ${{fmt(rate.p25)}}–${{fmt(rate.p75)}}`
      }},
      {{
        label: "Price Range & Duration",
        value: fee.min !== null ? `${{fee.min.toFixed(0)}}–${{fee.max.toFixed(0)}} MYR` : "—",
        sub: `Hourly: ${{fmt(rate.min)}}–${{fmt(rate.max)}} MYR/hr &bull; Med Dur: ${{fmt(dur.median)}}h`
      }}
    ];

    document.getElementById("kpi-grid").innerHTML = cards.map(c => `
      <div class="kpi-card">
        <div class="kpi-label">${{c.label}}</div>
        <div class="kpi-value">${{c.value}}</div>
        <div class="kpi-sub">${{c.sub}}</div>
      </div>
    `).join("");
  }}

  function renderVerticalBarChart(containerId, subId, records, field, bands, color) {{
    const container = document.getElementById(containerId);
    const subEl = document.getElementById(subId);
    const vals = records.map(r => r[field]).filter(v => typeof v === "number" && Number.isFinite(v));
    subEl.textContent = `n=${{vals.length}} priced`;

    if (vals.length === 0) {{
      container.innerHTML = `<div class="empty-banner">No priced meets in current selection.</div>`;
      return;
    }}

    const counts = bands.map(b => ({{
      label: b.label,
      count: vals.filter(b.fn).length
    }}));
    const maxCount = Math.max(1, ...counts.map(c => c.count));

    const W = 440, H = 200, padL = 24, padR = 16, padT = 22, padB = 34;
    const plotW = W - padL - padR;
    const plotH = H - padT - padB;
    const step = plotW / counts.length;
    const barW = Math.min(44, step * 0.64);

    let svg = `<svg viewBox="0 0 ${{W}} ${{H}}" width="100%" height="200" role="img">`;
    svg += `<line x1="${{padL}}" y1="${{padT + plotH}}" x2="${{W - padR}}" y2="${{padT + plotH}}" stroke="#243047" stroke-width="1"/>`;
    counts.forEach((c, idx) => {{
      const h = (c.count / maxCount) * plotH;
      const x = padL + idx * step + (step - barW) / 2;
      const y = padT + plotH - h;
      const pct = ((c.count / vals.length) * 100).toFixed(0);
      svg += `<rect x="${{x.toFixed(1)}}" y="${{y.toFixed(1)}}" width="${{barW.toFixed(1)}}" height="${{h.toFixed(1)}}" rx="4" fill="${{color}}" opacity="0.9" />`;
      svg += `<text x="${{(x + barW / 2).toFixed(1)}}" y="${{Math.max(12, y - 5).toFixed(1)}}" text-anchor="middle" fill="#e5e7eb" font-size="11" font-weight="600">${{c.count}} (${{pct}}%)</text>`;
      svg += `<text x="${{(x + barW / 2).toFixed(1)}}" y="${{H - 12}}" text-anchor="middle" fill="#94a3b8" font-size="11">${{esc(c.label)}}</text>`;
    }});
    svg += `</svg>`;
    container.innerHTML = svg;
  }}

  function renderDuprChart(records) {{
    const container = document.getElementById("chart-dupr");
    const subEl = document.getElementById("dupr-chart-sub");
    subEl.textContent = `n=${{records.length}} meets`;
    if (records.length === 0) {{
      container.innerHTML = `<div class="empty-banner">No meets in current selection.</div>`;
      return;
    }}

    const rows = SKILL_BUCKETS.map(b => {{
      const grp = records.filter(r => r.skill_bucket === b);
      const rateSt = computeStats(grp, "rate_per_hour_myr");
      return {{
        label: b,
        count: grp.length,
        pct: (grp.length / records.length) * 100,
        medRate: rateSt.median
      }};
    }});
    const maxCount = Math.max(1, ...rows.map(r => r.count));

    const W = 460, rowH = 38, padL = 178, padR = 96, padT = 8;
    const H = padT + rows.length * rowH + 6;
    const barMaxW = W - padL - padR;

    let svg = `<svg viewBox="0 0 ${{W}} ${{H}}" width="100%" height="${{H}}" role="img">`;
    rows.forEach((r, i) => {{
      const y = padT + i * rowH;
      const bw = (r.count / maxCount) * barMaxW;
      const shortLabel = r.label.replace("Open / All Levels / Unspecified", "Open / Unspecified");
      svg += `<text x="${{padL - 8}}" y="${{y + 18}}" text-anchor="end" fill="#cbd5e1" font-size="11">${{esc(shortLabel)}}</text>`;
      svg += `<rect x="${{padL}}" y="${{y + 6}}" width="${{barMaxW}}" height="18" rx="4" fill="#172033" />`;
      if (bw > 0) {{
        svg += `<rect x="${{padL}}" y="${{y + 6}}" width="${{bw.toFixed(1)}}" height="18" rx="4" fill="#a78bfa" opacity="0.88" />`;
      }}
      const rateTxt = r.medRate !== null ? ` • ${{r.medRate.toFixed(1)}}/hr` : "";
      svg += `<text x="${{padL + barMaxW + 8}}" y="${{y + 18}}" fill="#e5e7eb" font-size="11" font-weight="600">${{r.count}} (${{r.pct.toFixed(0)}}%)${{rateTxt}}</text>`;
    }});
    svg += `</svg>`;
    container.innerHTML = svg;
  }}

  function renderRegionChart() {{
    const base = getWindowFiltered();
    const container = document.getElementById("chart-region");
    const subEl = document.getElementById("region-chart-sub");
    subEl.textContent = `Window pool n=${{base.length}}`;
    if (base.length === 0) {{
      container.innerHTML = `<div class="empty-banner">No meets in selected window pool.</div>`;
      return;
    }}

    const kl = base.filter(r => r.area_region === "KL City");
    const sel = base.filter(r => r.area_region === "Selangor / Klang Valley");
    const items = [
      {{ name: "KL City", count: kl.length, fee: computeStats(kl, "fee_myr"), rate: computeStats(kl, "rate_per_hour_myr"), color: "#10b981" }},
      {{ name: "Selangor / KV", count: sel.length, fee: computeStats(sel, "fee_myr"), rate: computeStats(sel, "rate_per_hour_myr"), color: "#38bdf8" }}
    ];
    const maxCnt = Math.max(1, ...items.map(i => i.count));
    const W = 460, H = 170;

    let svg = `<svg viewBox="0 0 ${{W}} ${{H}}" width="100%" height="170" role="img">`;
    items.forEach((it, idx) => {{
      const y = 18 + idx * 74;
      const bw = (it.count / maxCnt) * 230;
      const pct = ((it.count / base.length) * 100).toFixed(1);
      svg += `<text x="10" y="${{y + 15}}" fill="#e5e7eb" font-size="12" font-weight="600">${{it.name}}</text>`;
      svg += `<rect x="115" y="${{y + 2}}" width="230" height="20" rx="4" fill="#172033" />`;
      if (bw > 0) {{
        svg += `<rect x="115" y="${{y + 2}}" width="${{bw.toFixed(1)}}" height="20" rx="4" fill="${{it.color}}" opacity="0.9" />`;
      }}
      svg += `<text x="355" y="${{y + 16}}" fill="#f8fafc" font-size="12" font-weight="700">${{it.count}} (${{pct}}%)</text>`;
      svg += `<text x="115" y="${{y + 38}}" fill="#94a3b8" font-size="11">Med Session: ${{fmt(it.fee.median, "MYR ")}} &bull; Med Hourly: ${{fmt(it.rate.median, "MYR ")}}/hr</text>`;
    }});
    svg += `</svg>`;
    container.innerHTML = svg;
  }}

  function windowBadge(w) {{
    if (w === "target_4day") return `<span class="badge b-primary">Primary Dec 17–20</span>`;
    if (w === "benchmark_upcoming") return `<span class="badge b-upcoming">Bench Upcoming</span>`;
    if (w === "benchmark_recent") return `<span class="badge b-recent">Bench Recent</span>`;
    return `<span class="badge b-undated">Undated</span>`;
  }}

  function renderTable(records) {{
    const tbody = document.getElementById("meets-tbody");
    document.getElementById("table-count-label").textContent = `Showing ${{records.length}} meets`;

    if (records.length === 0) {{
      tbody.innerHTML = `<tr><td colspan="10"><div class="empty-banner">No meets match the current filters. Try switching Window Pool or clearing Search.</div></td></tr>`;
      return;
    }}

    const key = state.sortKey;
    const dir = state.sortDir === "asc" ? 1 : -1;
    const sorted = [...records].sort((a, b) => {{
      const va = a[key];
      const vb = b[key];
      if (va === null || va === undefined || va === "") return 1;
      if (vb === null || vb === undefined || vb === "") return -1;
      if (typeof va === "number" && typeof vb === "number") return (va - vb) * dir;
      return String(va).localeCompare(String(vb)) * dir;
    }});

    tbody.innerHTML = sorted.map(r => {{
      const dt = r.date_iso ? `${{esc(r.date_iso)}}` : "—";
      const wd = r.weekday ? ` <span style="color:var(--muted)">${{esc(r.weekday.slice(0,3))}}</span>` : "";
      const tm = r.time_display ? `<div style="color:var(--muted);font-size:0.76rem;">${{esc(r.time_display)}}</div>` : "";
      const titleHtml = r.url
        ? `<a class="meet-link" href="${{esc(r.url)}}" target="_blank" rel="noopener noreferrer">${{esc(r.title)}}</a>`
        : esc(r.title);
      return `<tr>
        <td style="white-space:nowrap;">${{dt}}${{wd}}${{tm}}</td>
        <td>${{titleHtml}}<div style="color:var(--muted);font-size:0.75rem;">${{esc(r.club_name)}}</div></td>
        <td>${{windowBadge(r.window_bucket)}}</td>
        <td><div>${{esc(r.area_region)}}</div><div style="color:var(--muted);font-size:0.76rem;">${{esc(r.sub_area)}}</div></td>
        <td>${{esc(r.venue)}}</td>
        <td>${{esc(r.skill_bucket)}}</td>
        <td>${{esc(r.format_category)}}</td>
        <td class="num">${{fmt(r.duration_hours)}}</td>
        <td class="num">${{fmt(r.fee_myr)}}</td>
        <td class="num"><strong>${{fmt(r.rate_per_hour_myr)}}</strong></td>
      </tr>`;
    }}).join("");
  }}

  function renderAll() {{
    const filtered = getFiltered();
    renderKPIs(filtered);
    renderVerticalBarChart("chart-session-bands", "session-chart-sub", filtered, "fee_myr", SESSION_BANDS, "#10b981");
    renderVerticalBarChart("chart-hourly-bands", "hourly-chart-sub", filtered, "rate_per_hour_myr", HOURLY_BANDS, "#38bdf8");
    renderDuprChart(filtered);
    renderRegionChart();
    renderTable(filtered);
  }}

  // Wire filters
  document.querySelectorAll("#window-filter .seg-btn").forEach(btn => {{
    btn.addEventListener("click", () => {{
      document.querySelectorAll("#window-filter .seg-btn").forEach(b => b.classList.remove("active"));
      btn.classList.add("active");
      state.windowFilter = btn.dataset.window;
      renderAll();
    }});
  }});

  document.querySelectorAll("#area-filter .seg-btn").forEach(btn => {{
    btn.addEventListener("click", () => {{
      document.querySelectorAll("#area-filter .seg-btn").forEach(b => b.classList.remove("active-blue"));
      btn.classList.add("active-blue");
      state.areaFilter = btn.dataset.area;
      renderAll();
    }});
  }});

  skillSelect.addEventListener("change", e => {{
    state.skillFilter = e.target.value;
    renderAll();
  }});

  document.getElementById("search-input").addEventListener("input", e => {{
    state.search = e.target.value;
    renderAll();
  }});

  document.querySelectorAll("th[data-sort]").forEach(th => {{
    th.addEventListener("click", () => {{
      const k = th.dataset.sort;
      if (state.sortKey === k) {{
        state.sortDir = state.sortDir === "asc" ? "desc" : "asc";
      }} else {{
        state.sortKey = k;
        state.sortDir = (k === "fee_myr" || k === "rate_per_hour_myr" || k === "duration_hours") ? "desc" : "asc";
      }}
      renderAll();
    }});
  }});

  renderAll();
}})();
</script>
</body>
</html>
"""


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Analyze Greater KL Reclub pickleball meets and generate summary JSON, Markdown report, and offline HTML dashboard."
    )
    parser.add_argument(
        "--input",
        default="reclub_kl_intel/data/kl_meets_raw.json",
        help="Path to raw meets JSON produced by collect_reclub_kl.py",
    )
    parser.add_argument(
        "--stats-out",
        default="reclub_kl_intel/data/summary_stats.json",
        help="Output path for summary_stats.json",
    )
    parser.add_argument(
        "--report-out",
        default="reclub_kl_intel/KL_RECLUB_MARKET_REPORT.md",
        help="Output path for KL_RECLUB_MARKET_REPORT.md",
    )
    parser.add_argument(
        "--dashboard-out",
        default="reclub_kl_intel/dashboard.html",
        help="Output path for offline dashboard.html",
    )
    return parser.parse_args()


def main() -> int:
    configure_console_utf8()
    args = parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"[error] Input file not found: {input_path}", file=sys.stderr)
        return 1

    with input_path.open("r", encoding="utf-8") as f:
        raw_payload = json.load(f)

    summary_stats, records = analyze_dataset(raw_payload, input_path)

    stats_path = Path(args.stats_out)
    stats_path.parent.mkdir(parents=True, exist_ok=True)
    with stats_path.open("w", encoding="utf-8") as f:
        json.dump(summary_stats, f, ensure_ascii=False, indent=2)

    report_path = Path(args.report_out)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_md = generate_markdown_report(summary_stats, records)
    with report_path.open("w", encoding="utf-8") as f:
        f.write(report_md)

    dashboard_path = Path(args.dashboard_out)
    dashboard_path.parent.mkdir(parents=True, exist_ok=True)
    dashboard_html = generate_dashboard_html(summary_stats, records)
    with dashboard_path.open("w", encoding="utf-8") as f:
        f.write(dashboard_html)

    ov = summary_stats["collection_overview"]
    print(
        f"[ok] Analyzed {ov['total_records']} meets "
        f"(Primary target_4day={ov['primary_target_4day_count']}, "
        f"Benchmark={ov['benchmark_pool_count']}, "
        f"Undated={ov['undated_count']})"
    )
    print(f"  -> {stats_path}")
    print(f"  -> {report_path}")
    print(f"  -> {dashboard_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
