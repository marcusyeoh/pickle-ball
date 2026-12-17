# Greater KL & Klang Valley Reclub Pickleball Market Report

- **Generated (UTC)**: `2026-12-17T03:20:08Z`
- **Primary Target Window**: **Thu Dec 17 – Sun Dec 20, 2026** (`target_4day`, active / non-ended meets only)
- **Total Collected Greater KL Meets**: **1022** (Primary Dec 17–20: **543** | Benchmark Pool: **479** [478 upcoming, 1 recent/ended] | Undated: **0**)

## 1. Executive Summary

- **Primary 4-Day Window (Dec 17–20, 2026)**: Discovered **543** active public meets (182 in KL City, 361 in Selangor / Klang Valley). Across 530 priced sessions, median fee is **MYR 23.00** (mean **MYR 35.55**, IQR `MYR 18.00–MYR 33.00`), and across 530 hourly-normalized sessions, median hourly rate is **MYR 9.00/hr** (mean **MYR 18.14/hr**).
- **Benchmark Pool (Upcoming > Dec 20 + Recent/Ended KL Meets)**: **479** verified meets (124 KL City, 355 Selangor / Klang Valley). Median session fee is **MYR 25.00** (mean **MYR 33.26**, IQR `MYR 18.00–MYR 33.00`), and median normalized rate is **MYR 9.67/hr** (mean **MYR 15.02/hr**).

## 2. Methodology & Reclub Public-Web Coverage Caveats

- **Discovery & Extraction**: Public Reclub Malaysia community hubs (`/communities/my/kuala-lumpur`, `/communities/my/selangor`, district hubs; note legacy `/col/kuala-lumpur-pickleball` returns 404), 730+ public club pages (`reclub.co/clubs/@...`), and individual public meet pages (`reclub.co/m/...`) were fetched over standard HTTP (`__NUXT_DATA__` SSR JSON + HTML fallbacks) without bypassing authentication or anti-bot gates.
- **Public-Web vs. Mobile-App Visibility Caveat**: Reclub hosts many private/club-only sessions and live real-time meet feeds inside its authenticated mobile app API that are **not** exposed on unauthenticated HTML pages or search engines. Consequently, the public-web sample represents openly discoverable public meets rather than 100% of private club inventory across Greater KL.
- **Strict Window Separation**: Ended meets (`is_ended = true`) and dates outside `2026-12-17` to `2026-12-20` are **never** mixed into Primary `target_4day` metrics. They are quarantined into the separate Benchmark Pool (`benchmark_upcoming` + `benchmark_recent`).
- **Pricing & Hourly Normalization**: Flat session fee (`fee_myr`) is paired with parsed session duration (`duration_hours`) to compute `rate_per_hour_myr = round(fee_myr / duration_hours, 2)` so 2-hour, 2.5-hour, and 3-hour games are compared fairly on an apples-to-apples MYR/hour basis. Percentiles (`P25`, `Median`, `P75`) use linear interpolation on sorted priced values.
- **Geography Guardrail**: Only Greater KL / Klang Valley venues (`KL City` and `Selangor / Klang Valley`) are retained; out-of-region Malaysian/Singaporean listings are excluded upstream.

## 3. Primary Window Meet Roster (Thu Dec 17 – Sun Dec 20, 2026)

All **543** active public Greater KL meets discovered for Dec 17–20, 2026:

| Date | Time | Meet Title & Link | Region / Sub-Area | Venue | Skill Bucket | Dur (hr) | Fee (MYR) | MYR/hr |
|---|---|---|---|---|---|---:|---:|---:|
| 2026-12-17 (Thu) | 9:00 AM | [☀️🥳[RM18]3HRS MORNING SPECIAL@ Cave by PP Club with The Lobster 🦞](https://reclub.co/m/4STM6H) | KL City — Kuala Lumpur | Cave by PP Club | Open / All Levels / Unspecified | 3.00 | 18.00 | 6.00 |
| 2026-12-17 (Thu) | 9:00 AM | [[RM16 \| 3HRS] THURS AM SOCIAL \| P3 MIDAH x LIFETIME LT48 PRO](https://reclub.co/m/NGQO50) | KL City — Kuala Lumpur | P3 Midah | Open / All Levels / Unspecified | 3.00 | 16.00 | 5.33 |
| 2026-12-17 (Thu) | 9:00 AM | [☀️ Tomaz❗️3 Hours ❗️RM20❗️ Intermediate & Social Game❗️ Sweat💦 GaoGao‼️🍭](https://reclub.co/m/T6N8QE) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Open / All Levels / Unspecified | 3.00 | 20.00 | 6.67 |
| 2026-12-17 (Thu) | 9:00 AM | [[TOMAZ] 🔥[3 HOURS] EXPLOSIVE: ELITE DRILL & TRAINING🔥](https://reclub.co/m/UQQ2D6) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Low Intermediate (2.5–2.99) | 3.00 | 60.00 | 20.00 |
| 2026-12-17 (Thu) | 9:30 AM | [KING COURT & SOCIAL GAMES📍Double Bounce ⏰ Thur 9:30am](https://reclub.co/m/E2YBO5) | Selangor / Klang Valley — Seri Kembangan | Double Bounce Balakong (Dbb) | Low Intermediate (2.5–2.99) | 3.00 | 15.00 | 5.00 |
| 2026-12-17 (Thu) | 9:55 AM | [Guided Drilling & Light Coaching by Certified Coach](https://reclub.co/m/9YU6XB) | KL City — Cheras KL | Alpha Genz Club ( Pickleball Sports Centre ) | Open / All Levels / Unspecified | 3.00 | 48.00 | 16.00 |
| 2026-12-17 (Thu) | 9:55 AM | [🔥【0-0-2】6 persons / court@ GPA, 10am to 12pm powered by LUZZ](https://reclub.co/m/U8FPCN) | Selangor / Klang Valley — Subang Jaya | Grand Pickleball Arena (GPA) | Low Intermediate (2.5–2.99) | 2.50 | 18.00 | 7.20 |
| 2026-12-17 (Thu) | 10:00 AM | [THU 10AM BALL MACHINE DRILLING SESSION @ Pickle Vibe Kepong](https://reclub.co/m/5318CL) | KL City — Kepong | The Pickle Vibe @ Kepong | Open / All Levels / Unspecified | 2.00 | 65.00 | 32.50 |
| 2026-12-17 (Thu) | 10:00 AM | [RM10 Social game Pickle Royal x Protech XP (free parking) Indoor Court 5](https://reclub.co/m/694TJX) | Selangor / Klang Valley — Tropicana | Pickle Royal, LG Sports Wing at Tropicana Clubhouse | Open / All Levels / Unspecified | 2.00 | 10.00 | 5.00 |
| 2026-12-17 (Thu) | 10:00 AM | [RM13 for 3 hours of social game AND drill with ball machine](https://reclub.co/m/697RWW) | Selangor / Klang Valley — Kajang | Syok Pickle | Open / All Levels / Unspecified | 3.00 | 13.00 | 4.33 |
| 2026-12-17 (Thu) | 10:00 AM | [DOUBLE A Drilling with game. 4 per court.](https://reclub.co/m/6AIPJN) | Selangor / Klang Valley — USJ | Sky Park @ One City Usj | Open / All Levels / Unspecified | 3.00 | 31.00 | 10.33 |
| 2026-12-17 (Thu) | 10:00 AM | [3hrs 7pax/court play @ Tomaz ,Intensive social & Intermedi play](https://reclub.co/m/A5CUPZ) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Open / All Levels / Unspecified | 3.00 | 26.00 | 8.67 |
| 2026-12-17 (Thu) | 10:00 AM | [Thursday Morning 🪜at SEJIWA‼️( +RM5 for NASI LEMAK) -[Weekdays Crew x Franklin]](https://reclub.co/m/FM47GT) | Selangor / Klang Valley — Cyberjaya | SEJIWA Social Club Pickleball | Open / All Levels / Unspecified | 3.00 | 18.00 | 6.00 |
| 2026-12-17 (Thu) | 10:00 AM | [[RM10-2 Hours💥☀️Open Play 🌈] “Group Therapy Episode #160” Get Together](https://reclub.co/m/NE0F57) | KL City — Chow Kit | The Hood | Open / All Levels / Unspecified | 2.00 | 10.00 | 5.00 |
| 2026-12-17 (Thu) | 10:00 AM | [[2hrs]Structural Drills with Pusun & [1hr] Social Games..RM20(DBB)](https://reclub.co/m/V3EQS1) | Selangor / Klang Valley — Seri Kembangan | Double Bounce Balakong (Dbb) | Beginner (<2.5) | 3.00 | 20.00 | 6.67 |
| 2026-12-17 (Thu) | 11:00 AM | [[2HR][RM30][ALL LEVEL][DRILL] Ladies Drill & Guided Open Play By PxP Marshal](https://reclub.co/m/2KCZDF) | KL City — Damansara Heights | The Pxp Pickleball Club | Open / All Levels / Unspecified | 2.00 | 30.00 | 15.00 |
| 2026-12-17 (Thu) | 11:00 AM | [🙂DUPR Game (Thursday 11am) ♥️ All Levels 🙂 Happy Dinkers 🙂](https://reclub.co/m/3K115M) | Selangor / Klang Valley — USJ | 91 Sports Arena | Open / All Levels / Unspecified | 2.00 | 20.00 | 10.00 |
| 2026-12-17 (Thu) | 11:00 AM | [[RM20] Meldak Guided Drill 4/5pax per court Advance Beginner and Intermediate with 60 balls](https://reclub.co/m/4CSXV9) | Selangor / Klang Valley — Shah Alam | Grand Rally Pickleball Shah Alam | Intermediate (3.0–3.49) | 2.00 | 20.00 | 10.00 |
| 2026-12-17 (Thu) | 11:00 AM | [Non Stop Drills with Josh Jenkins](https://reclub.co/m/9XMCSK) | KL City — Kuala Lumpur | The Backyard Training | Open / All Levels / Unspecified | 2.00 | 80.00 | 40.00 |
| 2026-12-17 (Thu) | 11:00 AM | [🙂Social Game [7pax/court] 🌟 91 USJ (Thursday 11am) ❤️ All Levels 🙂 Happy Dinkers 🙂](https://reclub.co/m/AYASAX) | Selangor / Klang Valley — USJ | 91 Sports Arena | Open / All Levels / Unspecified | 2.00 | 18.00 | 9.00 |
| 2026-12-17 (Thu) | 11:00 AM | [2hr 6/Court Intermediate Social PicklePro Wannabes [THU] @ Tomaz](https://reclub.co/m/EMWJPH) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Low Intermediate (2.5–2.99) | 2.00 | 17.00 | 8.50 |
| 2026-12-17 (Thu) | 11:00 AM | [Structured Skills & Drills Improvement](https://reclub.co/m/HWYQ0B) | Selangor / Klang Valley — Subang Jaya | MonsterBall Social Club | Open / All Levels / Unspecified | 2.00 | 130.00 | 65.00 |
| 2026-12-17 (Thu) | 11:00 AM | [‼️ Intermediate LT 48 Private Coaching Session ‼️power by Apex](https://reclub.co/m/LG3OA5) | Selangor / Klang Valley — Ampang Selangor | Apex Pickleball | Low Intermediate (2.5–2.99) | 2.00 | 150.00 | 75.00 |
| 2026-12-17 (Thu) | 11:00 AM | [Pickleball Social 17/12 with Everyone Mimpi Pickle](https://reclub.co/m/UWYHMU) | KL City — Bangsar | Kompleks Sukan Bangsar | Open / All Levels / Unspecified | 3.00 | 15.00 | 5.00 |
| 2026-12-17 (Thu) | 11:00 AM | [[11-12/12-1PM] 1-to-1 Private Coaching @ Ampang/KL/P3 Kuchai](https://reclub.co/m/YBMHBK) | KL City — Kuala Lumpur | Kuala Lumpur | Open / All Levels / Unspecified | 1.00 | 110.00 | 110.00 |
| 2026-12-17 (Thu) | 12:00 PM | [RM10 Social game Thurs 12pm Pickle Royal x Protech XP (free parking) Indoor Court](https://reclub.co/m/AVO759) | Selangor / Klang Valley — Tropicana | Pickle Royal, LG Sports Wing at Tropicana Clubhouse | Open / All Levels / Unspecified | 2.00 | 10.00 | 5.00 |
| 2026-12-17 (Thu) | 12:00 PM | [RM20 Singles Social (5/court) Thurs 12pm Pickle Royal x Protech XP (free parking) Indoor Court](https://reclub.co/m/G0ZMV8) | Selangor / Klang Valley — Tropicana | Pickle Royal, LG Sports Wing at Tropicana Clubhouse | Open / All Levels / Unspecified | 2.00 | 20.00 | 10.00 |
| 2026-12-17 (Thu) | 1:00 PM | [Master the basic kitchen dink with proper footwork and skills @Backyard Pickleball](https://reclub.co/m/2TABB4) | Selangor / Klang Valley — Petaling Jaya | The Backyard Pickleball | Open / All Levels / Unspecified | 2.00 | 65.00 | 32.50 |
| 2026-12-17 (Thu) | 1:00 PM | [🙂RM18🔥DUPR Game (Thursday 1pm) ♥️ All Levels 🙂 Happy Dinkers 🙂](https://reclub.co/m/AVWEZS) | Selangor / Klang Valley — USJ | 91 Sports Arena | Open / All Levels / Unspecified | 2.00 | 18.00 | 9.00 |
| 2026-12-17 (Thu) | 1:00 PM | [[TOFU × TOMAZ \| 3HRS KING'S COURT SOCIAL BATTLE] 🩷 EESOY × 11SIX24 × LIFETIME 🖤](https://reclub.co/m/AZYJBX) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Open / All Levels / Unspecified | 3.00 | 27.00 | 9.00 |
| 2026-12-17 (Thu) | 1:00 PM | [RM99 DAILY MEMBERSHIP PASS](https://reclub.co/m/T2V6M9) | KL City — Dutamas / Solaris | Picklestop | Open / All Levels / Unspecified | 6.00 | 15.00 | 2.50 |
| 2026-12-17 (Thu) | 1:00 PM | [SaintzPB SOCIAL INDOOR GAME RM20 - Beat the hosts win 💯+ drinks <3 courts> @Brio IPC](https://reclub.co/m/U7N4W5) | Selangor / Klang Valley — Mutiara Damansara | Brio Social Club - IPC Shopping Centre Mutiara Damansara | Open / All Levels / Unspecified | 3.00 | 20.00 | 6.67 |
| 2026-12-17 (Thu) | 1:00 PM | [TNP 3H 1pm Intermediate with Franklin 🇲🇾](https://reclub.co/m/UHLLB6) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Low Intermediate (2.5–2.99) | 3.00 | 25.00 | 8.33 |
| 2026-12-17 (Thu) | 1:00 PM | [[1-2/2-3PM] 1-to-1 Private Coaching @ Ampang/KL/P3 Kuchai](https://reclub.co/m/V8GESV) | KL City — Kuala Lumpur | Kuala Lumpur | Open / All Levels / Unspecified | 1.00 | 110.00 | 110.00 |
| 2026-12-17 (Thu) | 2:00 PM | [[HSP] 3 HRS THIRSTY THURSDAY 🥵 @ GRAND RALLY, SHAH ALAM](https://reclub.co/m/31B93K) | Selangor / Klang Valley — Shah Alam | Grand Rally Pickleball Shah Alam | Open / All Levels / Unspecified | 3.00 | 20.00 | 6.67 |
| 2026-12-17 (Thu) | 2:00 PM | [GROUP DRILLING SESSION WITH RPO CERTIFIED COACH SAMUEL](https://reclub.co/m/955K6E) | Selangor / Klang Valley — Petaling Jaya | DINK2 Pickleball courts | Open / All Levels / Unspecified | 2.00 | 35.00 | 17.50 |
| 2026-12-17 (Thu) | 2:00 PM | [1-On-1 Guided Drills Session with Coach Jeff](https://reclub.co/m/9DC1AQ) | Selangor / Klang Valley — Petaling Jaya | Base - Pickleball & Padel Club | Open / All Levels / Unspecified | 1.00 | 80.00 | 80.00 |
| 2026-12-17 (Thu) | 2:00 PM | [RM20 Singles Social (5/court) Thurs 2pm Pickle Royal x Protech XP (free parking) Indoor Court](https://reclub.co/m/9LM8OZ) | Selangor / Klang Valley — Tropicana | Pickle Royal, LG Sports Wing at Tropicana Clubhouse | Beginner (<2.5) | 2.00 | 20.00 | 10.00 |
| 2026-12-17 (Thu) | 2:00 PM | [[HSP] [DOUBLES DUPR] CHASE THAT RATING WITH US 📈🏓 @ GRAND RALLY, SHAH ALAM](https://reclub.co/m/AWKARL) | Selangor / Klang Valley — Shah Alam | Grand Rally Pickleball Shah Alam | Open / All Levels / Unspecified | 3.00 | 20.00 | 6.67 |
| 2026-12-17 (Thu) | 2:00 PM | [🫪APPC ALL LEVELS SOCIAL](https://reclub.co/m/BPMSCS) | KL City — Chow Kit | The Hood | Open / All Levels / Unspecified | 2.00 | 18.00 | 9.00 |
| 2026-12-17 (Thu) | 2:00 PM | [Thu 2PM BALL MACHINE DRILLING SESSION @ Pickle Vibe Kepong](https://reclub.co/m/RFLLUY) | KL City — Kepong | The Pickle Vibe @ Kepong | Open / All Levels / Unspecified | 2.00 | 65.00 | 32.50 |
| 2026-12-17 (Thu) | 2:30 PM | [[First Trial• RM10] Coaching+Drilling (Dink & Speed up) @THEPICKLEHUB](https://reclub.co/m/G74H2N) | Selangor / Klang Valley — Cheras Selangor | The Pickle Hub | Open / All Levels / Unspecified | 2.00 | 40.00 | 20.00 |
| 2026-12-17 (Thu) | 2:55 PM | [[Advance] Non Stop Drills](https://reclub.co/m/DTSFUK) | KL City — Kuala Lumpur | The Backyard Training | Intermediate (3.0–3.49) | 2.00 | 110.00 | 55.00 |
| 2026-12-17 (Thu) | 2:55 PM | [🏓🥎 PROMO‼️[RM15/3HRS 3-6PM THURSDAY SOCIAL] X FRANKLIN MY](https://reclub.co/m/Y8SEVO) | KL City — Cheras KL | Alpha Genz Club ( Pickleball Sports Centre ) | Open / All Levels / Unspecified | 3.00 | 15.00 | 5.00 |
| 2026-12-17 (Thu) | 3:00 PM | [[3-4/4-5PM] 1-to-1 Private Coaching @ Ampang/KL/P3 Kuchai](https://reclub.co/m/0RS3L0) | KL City — Kuala Lumpur | Kuala Lumpur | Open / All Levels / Unspecified | 1.00 | 110.00 | 110.00 |
| 2026-12-17 (Thu) | 3:00 PM | [Non Stop Drills with Josh Jenkins](https://reclub.co/m/HSAKVT) | KL City — Kuala Lumpur | Hyprground Pickleball S19 | Open / All Levels / Unspecified | 2.00 | 80.00 | 40.00 |
| 2026-12-17 (Thu) | 3:00 PM | [[RM20] Meldak Guided Drill 4/5pax per court Advance Beginner and Intermediate with 60 balls](https://reclub.co/m/LLA1ZJ) | Selangor / Klang Valley — Shah Alam | Grand Rally Pickleball Shah Alam | Intermediate (3.0–3.49) | 2.00 | 20.00 | 10.00 |
| 2026-12-17 (Thu) | 3:00 PM | [1-On-1 Guided Drills Session with Coach Jeff](https://reclub.co/m/SYIPKX) | Selangor / Klang Valley — Petaling Jaya | Base - Pickleball & Padel Club | Open / All Levels / Unspecified | 1.00 | 80.00 | 80.00 |
| 2026-12-17 (Thu) | 3:25 PM | [2H DRILL TO REACH 3.0 LVL](https://reclub.co/m/BYVIUI) | KL City — Dutamas / Solaris | Picklestop | Open / All Levels / Unspecified | 2.00 | 40.00 | 20.00 |
| 2026-12-17 (Thu) | 3:30 PM | [Top💖Drill and Apply with Coach Weepy 90Min🥒🥒](https://reclub.co/m/8MGPQZ) | Selangor / Klang Valley — Klang | KSP (KS Picklepoint) | Low Intermediate (2.5–2.99) | 1.50 | 25.00 | 16.67 |
| 2026-12-17 (Thu) | 4:00 PM | [COMPETITIVE INTERMEDIATE GAMES 🔥 (1 KING COURT 👑 )](https://reclub.co/m/5MWJ8M) | KL City — Segambut | Pickle Human Rooftop @Segambut | Intermediate (3.0–3.49) | 2.50 | 20.00 | 8.00 |
| 2026-12-17 (Thu) | 4:00 PM | [RM28 Singles social Pickle Royal x Protech XP (free parking) Indoor Court](https://reclub.co/m/7Z993Y) | Selangor / Klang Valley — Tropicana | Pickle Royal, LG Sports Wing at Tropicana Clubhouse | Open / All Levels / Unspecified | 2.00 | 28.00 | 14.00 |
| 2026-12-17 (Thu) | 4:00 PM | [THU 4PM BALL MACHINE DRILLING SESSION @ Pickle Vibe Kepong](https://reclub.co/m/CZE77E) | KL City — Kepong | The Pickle Vibe @ Kepong | Open / All Levels / Unspecified | 2.00 | 65.00 | 32.50 |
| 2026-12-17 (Thu) | 4:00 PM | [‼️ Advance LT 48 Private Coaching Session ‼️power by Apex](https://reclub.co/m/KQNJRC) | Selangor / Klang Valley — Ampang Selangor | Apex Pickleball | Low Intermediate (2.5–2.99) | 1.00 | 250.00 | 250.00 |
| 2026-12-17 (Thu) | 4:00 PM | [RM15 Social game (6/court) Thurs 4pm Pickle Royal x Protech XP (free parking) Indoor Court](https://reclub.co/m/LOZYJF) | Selangor / Klang Valley — Tropicana | Pickle Royal, LG Sports Wing at Tropicana Clubhouse | Open / All Levels / Unspecified | 2.00 | 15.00 | 7.50 |
| 2026-12-17 (Thu) | 5:00 PM | [💚 Thursday Socialssss 💚 Grand Rally @Shah Alam (Thursdays 5pm) 🌟 All levels](https://reclub.co/m/4SDTWE) | Selangor / Klang Valley — Shah Alam | Grand Rally Pickleball Shah Alam | Open / All Levels / Unspecified | 2.00 | 15.00 | 7.50 |
| 2026-12-17 (Thu) | 5:00 PM | [💚RM10(early bird) Singles Social 💚 Grand Rally @Shah Alam (Thursday 5pm) 🌟 All levels](https://reclub.co/m/9VNPW5) | Selangor / Klang Valley — Shah Alam | Grand Rally Pickleball Shah Alam | Open / All Levels / Unspecified | 2.00 | 15.00 | 7.50 |
| 2026-12-17 (Thu) | 5:00 PM | [🆘2+1 hours🆘 KALEIDO Advance ‼️RM 36.88 Coaching Drilling session‼️4 persons per courts](https://reclub.co/m/LDUXVO) | Selangor / Klang Valley — Ampang Selangor | Apex Pickleball | Open / All Levels / Unspecified | 3.00 | 36.88 | 12.29 |
| 2026-12-17 (Thu) | 5:00 PM | [[5-6/6-7PM] 1-to-1 Private Coaching @ Ampang/KL/P3 Kuchai](https://reclub.co/m/P3APGT) | KL City — Kuala Lumpur | Kuala Lumpur | Open / All Levels / Unspecified | 1.00 | 120.00 | 120.00 |
| 2026-12-17 (Thu) | 5:00 PM | [👶👧👦 Junior Group Lesson wt Coach Vicki](https://reclub.co/m/PVGU6T) | Selangor / Klang Valley — Tropicana | Ancubic pickle club | Beginner (<2.5) | 1.00 | 45.00 | 45.00 |
| 2026-12-17 (Thu) | 5:00 PM | [[RM10] Meldak Social Play All Level Can Join](https://reclub.co/m/R6ZMG3) | Selangor / Klang Valley — Shah Alam | Grand Rally Pickleball Shah Alam | Open / All Levels / Unspecified | 2.00 | 10.00 | 5.00 |
| 2026-12-17 (Thu) | 5:00 PM | [TNP 5pm Intermediate with Franklin 🇲🇾](https://reclub.co/m/UKVGHD) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Low Intermediate (2.5–2.99) | 3.00 | 29.00 | 9.67 |
| 2026-12-17 (Thu) | 5:45 PM | [AGROPICKLE BLIND TEAM OF 3 CHALLENGE #2 💥💥💥](https://reclub.co/m/JCSTA2) | Selangor / Klang Valley — Puchong | Pickledoh @ Uniten | Beginner (<2.5) | 2.00 | 15.00 | 7.50 |
| 2026-12-17 (Thu) | 6:00 PM | [RM32 Singles Social (5/court) Pickle Royal x Protech XP (free parking) Indoor Court](https://reclub.co/m/4RPSZJ) | Selangor / Klang Valley — Tropicana | Pickle Royal, LG Sports Wing at Tropicana Clubhouse | Open / All Levels / Unspecified | 2.00 | 32.00 | 16.00 |
| 2026-12-17 (Thu) | 6:00 PM | [RM48 2hrs PPR Certified Coach Guided drill for Beginners Thurs 6pm [Court ]](https://reclub.co/m/5B5ZE5) | Selangor / Klang Valley — Tropicana | Pickle Royal, LG Sports Wing at Tropicana Clubhouse | Open / All Levels / Unspecified | 2.00 | 48.00 | 24.00 |
| 2026-12-17 (Thu) | 6:00 PM | [KL \| RM18 💸 3HR 🏓 SOCIAL PLAY @ Hyprground Kuchai Lama](https://reclub.co/m/I7QKJS) | KL City — Kuchai Lama | Hyprground Courtyard Kuchai Lama | Low Intermediate (2.5–2.99) | 3.00 | 18.00 | 6.00 |
| 2026-12-17 (Thu) | 6:00 PM | [(RM 15❗️) 2HR 6-8pm❄️ THURSDAY SOCIAL FUN PLAY🥒 @Hyprground Sg Buloh](https://reclub.co/m/M1R16D) | Selangor / Klang Valley — Shah Alam | Hyprground Sungai Buloh | Low Intermediate (2.5–2.99) | 2.00 | 15.00 | 7.50 |
| 2026-12-17 (Thu) | 6:00 PM | [**RM15** OPEN SOCIAL RANDOM DOUBLES (3 COURTS/2 HOURS)](https://reclub.co/m/M2316U) | Selangor / Klang Valley — Cyberjaya | SEJIWA Social Club Pickleball | Open / All Levels / Unspecified | 2.00 | 15.00 | 7.50 |
| 2026-12-17 (Thu) | 6:00 PM | [RM22 Social game 6/court Pickle Royal x Protech XP (free parking) Indoor Court](https://reclub.co/m/VNMLFD) | Selangor / Klang Valley — Tropicana | Pickle Royal, LG Sports Wing at Tropicana Clubhouse | Beginner (<2.5) | 2.00 | 22.00 | 11.00 |
| 2026-12-17 (Thu) | 6:50 PM | [🔥Physio Promo + Club Member RM20🏓 [3Hrs]Thursday Night Social Game With Pickle&Chill🔥](https://reclub.co/m/NKOALA) | KL City — Dutamas / Solaris | Picklestop | Open / All Levels / Unspecified | 3.00 | 23.00 | 7.67 |
| 2026-12-17 (Thu) | 6:50 PM | [4 HRS RM22 DOUBLE LEAGUE ALL LEVEL](https://reclub.co/m/WAAX1J) | Selangor / Klang Valley — Klang | Klang Executive Club | Open / All Levels / Unspecified | 4.00 | 22.00 | 5.50 |
| 2026-12-17 (Thu) | 7:00 PM | [🔥[3hrs] Fair Tournament Battle for All 🏆🔥 \| DUPR 2.5-4++ \| LJP X Selkirk](https://reclub.co/m/LL2C1J) | KL City — Pudu / Imbi | Stadium Pickleball KWC | Low Intermediate (2.5–2.99) | 3.00 | 30.00 | 10.00 |
| 2026-12-17 (Thu) | 7:00 PM | [[RM125*] 1-to-1 Private Coaching @ Ampang/KL/P3 Kuchai](https://reclub.co/m/NRWADM) | KL City — Kuala Lumpur | Kuala Lumpur | Open / All Levels / Unspecified | 1.00 | 125.00 | 125.00 |
| 2026-12-17 (Thu) | 7:00 PM | [‼️ Intermediate LT 48 Private Coaching Session ‼️power by Apex](https://reclub.co/m/YA8XZ3) | Selangor / Klang Valley — Ampang Selangor | Apex Pickleball | Low Intermediate (2.5–2.99) | 1.00 | 150.00 | 150.00 |
| 2026-12-17 (Thu) | 7:00 PM | [🔥Pickle Social Club @ KLGCC ✨](https://reclub.co/m/YNJBEE) | KL City — Bukit Kiara | Pickle Social Club | Low Intermediate (2.5–2.99) | 2.00 | — | — |
| 2026-12-17 (Thu) | 7:45 PM | [4 Hrs 🏓💦 PPP 👽🥷🏻🧚🏻‍♂️Social All level with Yeong sir & friends](https://reclub.co/m/GGY9JU) | Selangor / Klang Valley — Seri Kembangan | Pickle Padel Pop • Balakong | Open / All Levels / Unspecified | 4.00 | 25.00 | 6.25 |
| 2026-12-17 (Thu) | 7:55 PM | [[KLPB] 3HRS Intense▪Round Robin @ The Kitch’n Club KD [Franklin MY]](https://reclub.co/m/2PHMJM) | Selangor / Klang Valley — Petaling Jaya | The Kitch’n Club | Low Intermediate (2.5–2.99) | 3.00 | 33.00 | 11.00 |
| 2026-12-17 (Thu) | 7:55 PM | [👉 3 HRS [2.75 - 3.0+] Competitive Social, Fun But Intense Play 🟢 LT Ball 🟢 Arronax📍P3 💰 RM30](https://reclub.co/m/4HYE32) | KL City — Kuchai Lama | P3 Courts | Low Intermediate (2.5–2.99) | 3.00 | 30.00 | 10.00 |
| 2026-12-17 (Thu) | 7:55 PM | [[Social Game] ~ Thursday Night <FRIENDLY>](https://reclub.co/m/5CCYLL) | Selangor / Klang Valley — Shah Alam | Pickleball Playground | Open / All Levels / Unspecified | 2.00 | 24.00 | 12.00 |
| 2026-12-17 (Thu) | 7:55 PM | [3HRS 🔥 2.8+ Competitive 👑 KING COURT Challenge • UNLIMITED STAY @ Franklin X-40](https://reclub.co/m/E1ENZ6) | Selangor / Klang Valley — USJ | Pickle Haven USJ | Low Intermediate (2.5–2.99) | 3.00 | 29.00 | 9.67 |
| 2026-12-17 (Thu) | 7:55 PM | [🌴[3Hrs++✌🏻RM22]💚WITH KING COURT👑 P4 Renovated Courts ☀️INTERMEDIADE & SOCIAL🏓](https://reclub.co/m/GITILZ) | KL City — Bukit Jalil | P4 Pickleball Sports (Bukit Jalil) | Intermediate (3.0–3.49) | 3.00 | 22.00 | 7.33 |
| 2026-12-17 (Thu) | 7:55 PM | [🥒🌟[3HRS RM23]🪜 LADDER GAME FIX OR RANDOM PARTNER @PICKLD Balakong](https://reclub.co/m/H0ZJDH) | Selangor / Klang Valley — Seri Kembangan | Pickld | Open / All Levels / Unspecified | 3.00 | 23.00 | 7.67 |
| 2026-12-17 (Thu) | 7:55 PM | [Intermediate Game (002 Format)](https://reclub.co/m/HD5ZKU) | KL City — Kuala Lumpur | Hyprground Pickleball S19 | Intermediate (3.0–3.49) | 2.00 | 25.00 | 12.50 |
| 2026-12-17 (Thu) | 7:55 PM | [💥4hrs💥Rm36💥Competitive Session @ Starling Pickl3 Town](https://reclub.co/m/KRVTJ0) | Selangor / Klang Valley — Damansara Utama | Starling Pickl3 Town | Low Intermediate (2.5–2.99) | 4.00 | 36.00 | 9.00 |
| 2026-12-17 (Thu) | 7:55 PM | [8-10pm [Indoor] Intermediate/Social Game 🍨](https://reclub.co/m/RRAI6A) | Selangor / Klang Valley — Bandar Utama | PickleGround One World Hotel, OU | Open / All Levels / Unspecified | 2.00 | 26.00 | 13.00 |
| 2026-12-17 (Thu) | 7:55 PM | [3hrs Men Double Sparing](https://reclub.co/m/WKGQUN) | Selangor / Klang Valley — Seri Kembangan | Pickld | Beginner (<2.5) | 3.00 | 25.00 | 8.33 |
| 2026-12-17 (Thu) | 7:55 PM | [🎁🪜 3 HOURS LADDER GAME (MIX OR FIXED) WITH 💰 CASH PRIZE ➕ 5 x LUCKY DRAW 🎁](https://reclub.co/m/YLS21C) | KL City — Cheras KL | Alpha Genz Club ( Pickleball Sports Centre ) | Low Intermediate (2.5–2.99) | 3.00 | 22.00 | 7.33 |
| 2026-12-17 (Thu) | 8:00 PM | [✨ Athlon ✨ DRILL & PLAY 🏓 x Arronax Malaysia 6pax/court](https://reclub.co/m/0U52ZI) | Selangor / Klang Valley — Selangor | Athlon Sports Centre @ Broga | Open / All Levels / Unspecified | 2.00 | 16.00 | 8.00 |
| 2026-12-17 (Thu) | 8:00 PM | [Non Stop Drills with Josh Jenkins](https://reclub.co/m/1UUTA0) | KL City — Kuala Lumpur | Hyprground Pickleball S19 | Open / All Levels / Unspecified | 2.00 | 120.00 | 60.00 |
| 2026-12-17 (Thu) | 8:00 PM | [🃏 🎉[3HR+] Christmas gifts & king court @ HYPRGROUND SG BULOH](https://reclub.co/m/2NGEES) | Selangor / Klang Valley — Shah Alam | Hyprground Sungai Buloh | Open / All Levels / Unspecified | 3.00 | 28.00 | 9.33 |
| 2026-12-17 (Thu) | 8:00 PM | [[RM35/3HRS]🔥2.75+ 1 KING COURT👑 COMPETITIVE SOCIAL AT PICKLE LOFT BANDAR SRI DAMANSARA](https://reclub.co/m/3AQ7UM) | KL City — Kuala Lumpur | Pickle Loft Bandar Sri Damansara | Low Intermediate (2.5–2.99) | 3.00 | 35.00 | 11.67 |
| 2026-12-17 (Thu) | 8:00 PM | [FH/BH Dinking & Speed Up Counter - Coaching & Guided Drills Session with Coach Jeff](https://reclub.co/m/4ULNLF) | KL City — Setapak | Connect 22 Racquet Club | Open / All Levels / Unspecified | 2.00 | 65.00 | 32.50 |
| 2026-12-17 (Thu) | 8:00 PM | [‼️[3HRS \| RM26] INTERMEDIATE GAME‼️RACQUET CLUB PUCHONG](https://reclub.co/m/5EO909) | Selangor / Klang Valley — Subang Jaya | Racquet Club Puchong "RCP" (Badminton & Pickleball Courts) | Low Intermediate (2.5–2.99) | 3.00 | 26.00 | 8.67 |
| 2026-12-17 (Thu) | 8:00 PM | [🌠 THURSDAY SOCIAL @ P3 {Powered by Arronax Malaysia}](https://reclub.co/m/6UZH3B) | KL City — Kuala Lumpur | P3 Midah | Low Intermediate (2.5–2.99) | 2.00 | 23.00 | 11.50 |
| 2026-12-17 (Thu) | 8:00 PM | [3 HOURS! 🔥 KING'S COURT [INTERMEDIATE SESSION] 🔥 POWERED BY AIMS 🦅](https://reclub.co/m/9X107P) | Selangor / Klang Valley — Shah Alam | Pickleball Playground | Intermediate (3.0–3.49) | 3.00 | 28.00 | 9.33 |
| 2026-12-17 (Thu) | 8:00 PM | [[2HR•RM18•LUCKY DRAW] Social/ Competitive✨ 7 PER COURT ‼️WINNER STY](https://reclub.co/m/AKDGHJ) | Selangor / Klang Valley — Kajang | The Pickleball Place Kajang | Open / All Levels / Unspecified | 2.00 | 18.00 | 9.00 |
| 2026-12-17 (Thu) | 8:00 PM | [RM22 DUPR/Social (6/court) Pickle Royal x Protech XP (free parking) Indoor Court](https://reclub.co/m/CCA6GY) | Selangor / Klang Valley — Tropicana | Pickle Royal, LG Sports Wing at Tropicana Clubhouse | Open / All Levels / Unspecified | 2.00 | 22.00 | 11.00 |
| 2026-12-17 (Thu) | 8:00 PM | [😊DUPR Game 🌟 91 USJ (Thursday 8pm) ♥️ All Levels 🙂 Happy Dinkers 🙂](https://reclub.co/m/CHPWBD) | Selangor / Klang Valley — USJ | 91 Sports Arena | Open / All Levels / Unspecified | 2.00 | 29.00 | 14.50 |
| 2026-12-17 (Thu) | 8:00 PM | [3.0++ Intermediate Play 🏓🏓🏓](https://reclub.co/m/F6E5Q0) | Selangor / Klang Valley — Seri Kembangan | Double Bounce Balakong (Dbb) | Intermediate (3.0–3.49) | 3.00 | 28.00 | 9.33 |
| 2026-12-17 (Thu) | 8:00 PM | [[RM22/3hrs]✨ Competitive Intermediate Games🔥@ Puchong/Bukit Jalil](https://reclub.co/m/FXUU19) | Selangor / Klang Valley — Puchong | Pickle Wave | Low Intermediate (2.5–2.99) | 3.00 | 22.00 | 7.33 |
| 2026-12-17 (Thu) | 8:00 PM | [🙂Fixed Partner with Handicap [DUPR Game] 🌟91 USJ (Thu 8PM) ♥️ All Levels 🙂 Happy Dinkers 🙂](https://reclub.co/m/G4IWIC) | Selangor / Klang Valley — USJ | 91 Sports Arena | Open / All Levels / Unspecified | 2.00 | 29.00 | 14.50 |
| 2026-12-17 (Thu) | 8:00 PM | [[ 🗝 PRIVATE EVENT - BY INVITATION ONLY 🎟 ]](https://reclub.co/m/G52AZI) | KL City — Kepong | Picklejam Courts, Lotus Kepong | Beginner (<2.5) | 4.00 | — | — |
| 2026-12-17 (Thu) | 8:00 PM | [🐯MTPC \| 2026 Finale](https://reclub.co/m/HGCMRJ) | KL City — Kuala Lumpur | Cave by PP Club | Open / All Levels / Unspecified | 3.00 | 30.00 | 10.00 |
| 2026-12-17 (Thu) | 8:00 PM | [RM32 Singles Social (5/court) Thurs 8pm Pickle Royal x Protech XP Court](https://reclub.co/m/HISVOG) | Selangor / Klang Valley — Tropicana | Pickle Royal, LG Sports Wing at Tropicana Clubhouse | Open / All Levels / Unspecified | 2.00 | 32.00 | 16.00 |
| 2026-12-17 (Thu) | 8:00 PM | [【3Hours】2.5++ Social Game - P3 Courts Kuchai Lama](https://reclub.co/m/I47B7F) | KL City — Kuchai Lama | P3 Courts | Low Intermediate (2.5–2.99) | 3.00 | 33.00 | 11.00 |
| 2026-12-17 (Thu) | 8:00 PM | [[8-9/9-10PM] 1-to-1 Private Coaching @ KL/PJ Area](https://reclub.co/m/IC55EQ) | KL City — Kuala Lumpur | Kuala Lumpur | Open / All Levels / Unspecified | 1.00 | 100.00 | 100.00 |
| 2026-12-17 (Thu) | 8:00 PM | [Drilling/Practice Sessions](https://reclub.co/m/IMOM22) | KL City — Bukit Jalil | Pickle Pop Club @ Bukit Jalil | Open / All Levels / Unspecified | 2.00 | 45.00 | 22.50 |
| 2026-12-17 (Thu) | 8:00 PM | [🔥3HRS [2.75+] INTERMEDIATE SOCIAL 🔥P3 KUCHAI \| ARRONAX MY](https://reclub.co/m/JDLRVY) | KL City — Kuchai Lama | P3 Courts | Low Intermediate (2.5–2.99) | 3.00 | 33.00 | 11.00 |
| 2026-12-17 (Thu) | 8:00 PM | [🤩[3Hr \| Rm24 \| 6per court]‼️+-2.75⚠️ Intermediate Sparring 📍4 courts](https://reclub.co/m/JWTOA2) | Selangor / Klang Valley — Subang Jaya | The Pickle Fence | Low Intermediate (2.5–2.99) | 3.00 | 24.00 | 8.00 |
| 2026-12-17 (Thu) | 8:00 PM | [🎯SOCIAL｜ 🎾BEGINNER FRIENDLY GAME 🤩](https://reclub.co/m/KD1H1A) | Selangor / Klang Valley — Klang | Pickle First Club | Beginner (<2.5) | 2.00 | 17.00 | 8.50 |
| 2026-12-17 (Thu) | 8:00 PM | [Damansara Intermediate Game x PROTECH XP](https://reclub.co/m/M28CEW) | Selangor / Klang Valley — Petaling Jaya | The Kitch’n Club | Low Intermediate (2.5–2.99) | 2.00 | 22.00 | 11.00 |
| 2026-12-17 (Thu) | 8:00 PM | [RM22✨️DUPR Doubles✨️ Women & Men D./Grouped by Rating @ Connect 22 [Powered by Franklin MY]](https://reclub.co/m/M3QM14) | KL City — Setapak | Connect22 Racquet Club @ Setapak | Open / All Levels / Unspecified | 2.00 | 22.00 | 11.00 |
| 2026-12-17 (Thu) | 8:00 PM | [KL • 3HRS INTENSE SPARRING 🔥](https://reclub.co/m/MEFYZT) | Selangor / Klang Valley — Ampang Selangor | Apex Pickleball | Open / All Levels / Unspecified | 3.00 | 28.00 | 9.33 |
| 2026-12-17 (Thu) | 8:00 PM | [3hrs Intermediate Play with GDC powered by Franklin MY](https://reclub.co/m/MTBZLI) | KL City — Setapak | Connect 22 Racquet Club | Intermediate (3.0–3.49) | 3.00 | 28.00 | 9.33 |
| 2026-12-17 (Thu) | 8:00 PM | [[TOFU × 91 \| KING’S COURT SOCIAL BATTLE] 🌸 EESOY × 11SIX24 × LIFETIME 🌸](https://reclub.co/m/MV6FUD) | Selangor / Klang Valley — Subang Jaya | 91 Pickleball Club | Open / All Levels / Unspecified | 2.00 | 30.00 | 15.00 |
| 2026-12-17 (Thu) | 8:00 PM | [💰 🔥 RM152 Mini Battle @GPA! Pre-Tournament Night 🏆 Powered by AIMs](https://reclub.co/m/NAKWJ1) | Selangor / Klang Valley — Subang Jaya | Grand Pickleball Arena (GPA) | Low Intermediate (2.5–2.99) | 3.00 | 35.00 | 11.67 |
| 2026-12-17 (Thu) | 8:00 PM | [✨THU DUPR LABS✨ ROUND ROBIN✨Pickle X Shah Alam 🏓](https://reclub.co/m/NLLLW2) | Selangor / Klang Valley — Klang | KSP (KS Picklepoint) | Beginner (<2.5) | 2.00 | 27.00 | 13.50 |
| 2026-12-17 (Thu) | 8:00 PM | [🏓[XPC THURS] 2026 Doubles](https://reclub.co/m/OEUN4T) | Selangor / Klang Valley — Klang | KSP (KS Picklepoint) | Low Intermediate (2.5–2.99) | 2.50 | 30.00 | 12.00 |
| 2026-12-17 (Thu) | 8:00 PM | [🔥[3 HOURS] EXPLOSIVE : DRILL & TRAINING🔥](https://reclub.co/m/SO63X3) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Low Intermediate (2.5–2.99) | 3.00 | 60.00 | 20.00 |
| 2026-12-17 (Thu) | 8:00 PM | [AIMs for the Top: Awesome Weekly Ladder 🏆](https://reclub.co/m/TB95FK) | Selangor / Klang Valley — Subang Jaya | Grand Pickleball Arena (GPA) | Low Intermediate (2.5–2.99) | 3.00 | 30.00 | 10.00 |
| 2026-12-17 (Thu) | 8:00 PM | [[RM18] [Paddle On SOCIAL GAME + KING COURT] [SELKIRK PADDLE TESTING] [Pickle Hive]](https://reclub.co/m/U0NTH8) | Selangor / Klang Valley — Shah Alam | Pickle Hive | Open / All Levels / Unspecified | 2.00 | 18.00 | 9.00 |
| 2026-12-17 (Thu) | 8:00 PM | [VPC x KASACA Intermediate session @PBP , 2 courts, 7pax per court - RM 20](https://reclub.co/m/V1RIA5) | Selangor / Klang Valley — Shah Alam | Pickleball Playground | Beginner (<2.5) | 2.00 | 20.00 | 10.00 |
| 2026-12-17 (Thu) | 8:00 PM | [PiKL - Selkirk Omni. Boomstik and Boomstik ST comparison. Intermediate Level @ TTDI](https://reclub.co/m/VILVHE) | KL City — TTDI | Kings Court @ TTDI | Intermediate (3.0–3.49) | 2.00 | 25.00 | 12.50 |
| 2026-12-17 (Thu) | 8:00 PM | [[6per court 🔥]🪜Intermediate Ladder Game 🥒](https://reclub.co/m/WQFE5L) | Selangor / Klang Valley — Kajang | The Pickleball Place Kajang | Intermediate (3.0–3.49) | 3.00 | 33.00 | 11.00 |
| 2026-12-17 (Thu) | 8:00 PM | [Skill Enhancement Session with RPO Certified Coach (Coach Yeap) and Advanced Player (Ryan Lim)](https://reclub.co/m/WRH7P3) | Selangor / Klang Valley — Cheras Selangor | The Pickle Hub | Advanced (3.5+) | 3.00 | 100.00 | 33.33 |
| 2026-12-17 (Thu) | 8:00 PM | [3hrs 🔥 Drill • Game • Thrill • Friendly! 🏓](https://reclub.co/m/XMYU8E) | KL City — Sungai Besi | Flex Arena | Low Intermediate (2.5–2.99) | 3.00 | 18.00 | 6.00 |
| 2026-12-17 (Thu) | 8:00 PM | [[BEGINNERS DUPR NR - 2.5] [2H] [7/Court]](https://reclub.co/m/YLISNA) | Selangor / Klang Valley — Seri Kembangan | Pickle Valley 2 , Balakong | Beginner (<2.5) | 2.00 | 25.00 | 12.50 |
| 2026-12-17 (Thu) | 8:00 PM | [Early bird ‼️ [3HRS RM22] ‼️ SUPER THURSDAY ALL LEVEL NIGHT‼️ with JASON🔥@Bukit Jalil](https://reclub.co/m/YRFW7J) | KL City — Bukit Jalil | Pickle Pop Club @ Bukit Jalil | Open / All Levels / Unspecified | 3.00 | 22.00 | 7.33 |
| 2026-12-17 (Thu) | 8:55 PM | [(RM25/3HR)Pickle Raver🪩X PickleLuxx 🏓📚Session 6 Courts For 3 Hours.](https://reclub.co/m/2UC7YP) | KL City — Kuala Lumpur | Pickle World @ AMP | Low Intermediate (2.5–2.99) | 3.00 | 25.00 | 8.33 |
| 2026-12-17 (Thu) | 8:55 PM | [🔵🟣3HRS OPEN PLAY SPARRING🟣🔵 Powered by HYS](https://reclub.co/m/3RFL0A) | Selangor / Klang Valley — Shah Alam | PickleX Shah Alam iCity | Low Intermediate (2.5–2.99) | 3.50 | 22.00 | 6.29 |
| 2026-12-17 (Thu) | 8:55 PM | [🌴[4Hrs++✌🏻RM33]💚WITH KING COURT👑JOOLA TOMAZ☀️INTERMEDIADE & SOCIAL🏓](https://reclub.co/m/BEQIJD) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Intermediate (3.0–3.49) | 4.00 | 33.00 | 8.25 |
| 2026-12-17 (Thu) | 9:00 PM | [SaintzPB 🪜 LADDER GAME >2.5+ <TOP COURT = KING/ QUEENS COURT> @BRIO IPC](https://reclub.co/m/1CZVLW) | Selangor / Klang Valley — Mutiara Damansara | Brio Social Club - IPC Shopping Centre Mutiara Damansara | Low Intermediate (2.5–2.99) | 2.50 | 26.00 | 10.40 |
| 2026-12-17 (Thu) | 9:00 PM | [PICKLEFAMILY COLOR BLOCKING LADIES NITE](https://reclub.co/m/35VILP) | Selangor / Klang Valley — Selayang | Game Point @ Avia Plus | Open / All Levels / Unspecified | 2.00 | 15.00 | 7.50 |
| 2026-12-17 (Thu) | 9:00 PM | [1 ON 2 PRIVATE COACHING [COACH AU YONG]](https://reclub.co/m/64LO8P) | KL City — Setapak | Pickle Valley @ Setapak | Open / All Levels / Unspecified | 1.00 | 100.00 | 100.00 |
| 2026-12-17 (Thu) | 9:00 PM | [[Rm23] Social Fight 🏆🔥 PickleLuxx (ALL LEVEL)](https://reclub.co/m/73H6F7) | Selangor / Klang Valley — Klang | Pickleball Valley | Open / All Levels / Unspecified | 2.00 | 23.00 | 11.50 |
| 2026-12-17 (Thu) | 9:00 PM | [⏰3HRS NETFLIKR OPEN SOCIAL NIGHT FIXED PARTNER 👬👭👫❤️🖤](https://reclub.co/m/7KND5T) | Selangor / Klang Valley — Puchong | Pickledoh @ Uniten | Open / All Levels / Unspecified | 3.00 | 20.00 | 6.67 |
| 2026-12-17 (Thu) | 9:00 PM | [🍬🍭TPG CANDY RALLY GAME (FIXED/SPLIT PAIR) @ TBG 🏆](https://reclub.co/m/7YZDDF) | Selangor / Klang Valley — Selayang | KL Pickleball Club @ TBG Mall | Beginner (<2.5) | 2.00 | 22.00 | 11.00 |
| 2026-12-17 (Thu) | 9:00 PM | [🔴 [3Hrs Special]⭐️Thurs 3.0 Intermediate -002 Format ✅ KING STREAK REWARD(ATH 15) ALIVE X Reskills](https://reclub.co/m/8JYDQD) | Selangor / Klang Valley — Tropicana | Ancubic pickle club | Low Intermediate (2.5–2.99) | 3.00 | 23.00 | 7.67 |
| 2026-12-17 (Thu) | 9:00 PM | [🔥THE OWL AFTER DARK – XI Pickle Club🦉](https://reclub.co/m/9VDDI3) | Selangor / Klang Valley — Kajang | Racquet & Paddle Club | Open / All Levels / Unspecified | 3.00 | 20.00 | 6.67 |
| 2026-12-17 (Thu) | 9:00 PM | [THURS SOCIAL [2HRS \| AIRCOND] RM26 EARLY BIRD \| ALL LEVELS@THE HOOD \| LIFETIME LT48 PRO🏓✨](https://reclub.co/m/9X7GGN) | KL City — Chow Kit | The Hood | Open / All Levels / Unspecified | 2.00 | 26.00 | 13.00 |
| 2026-12-17 (Thu) | 9:00 PM | [The Panthers Adv & Int Session 3.5+ Tournament Sparring(Sponsored by DINKiT)](https://reclub.co/m/ARC24L) | Selangor / Klang Valley — Cheras Selangor | The Pickle Hub | Advanced (3.5+) | 3.00 | 32.00 | 10.67 |
| 2026-12-17 (Thu) | 9:00 PM | [pickleball tgt](https://reclub.co/m/FHLNB0) | KL City — Bukit Jalil | Pickle Pop Club @ Bukit Jalil | Open / All Levels / Unspecified | 2.00 | 28.00 | 14.00 |
| 2026-12-17 (Thu) | 9:00 PM | [Chillactive 9→11pm](https://reclub.co/m/GNBCOR) | Selangor / Klang Valley — Petaling Jaya | PJ Collective | Open / All Levels / Unspecified | 2.00 | 25.00 | 12.50 |
| 2026-12-17 (Thu) | 9:00 PM | [3.0++ Intermediate Competitive Social • Pickle Ninja @ Tomaz subang (28 🥷 4 courts)](https://reclub.co/m/LIH7HP) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Intermediate (3.0–3.49) | 2.00 | 29.00 | 14.50 |
| 2026-12-17 (Thu) | 9:00 PM | [(Rm22 ) Good Games , Great Friends 9.00PM >11.00PM](https://reclub.co/m/ORK5PW) | KL City — Setapak | Pickle Valley @ Setapak | Open / All Levels / Unspecified | 2.00 | 22.00 | 11.00 |
| 2026-12-17 (Thu) | 9:00 PM | [Destress social game](https://reclub.co/m/S7NQRH) | KL City — Kuchai Lama | Hyprground Courtyard Kuchai Lama | Open / All Levels / Unspecified | 2.00 | 20.00 | 10.00 |
| 2026-12-17 (Thu) | 9:00 PM | [LADIES NIGHT PICKLEBALL](https://reclub.co/m/VJYV78) | Selangor / Klang Valley — Selayang | FORUM BTP, BANDAR TASIK PUTERI | Open / All Levels / Unspecified | 2.00 | 15.00 | 7.50 |
| 2026-12-17 (Thu) | 9:00 PM | [©️Courtless THURSDAY Sparring × SYPIK HANGOUTS [3HRS] @ Pickle Nation](https://reclub.co/m/WE7HNB) | Selangor / Klang Valley — Shah Alam | Pickle Nation Malaysia | Intermediate (3.0–3.49) | 3.00 | 27.00 | 9.00 |
| 2026-12-17 (Thu) | 9:00 PM | [🐍 [RM16] VIPERS SOCIAL RALLY + KING COURT [7 PAX/COURT] 🔥](https://reclub.co/m/WQQ5KI) | Selangor / Klang Valley — Tropicana | Ancubic pickle club | Open / All Levels / Unspecified | 2.00 | 16.00 | 8.00 |
| 2026-12-17 (Thu) | 9:00 PM | [2 KING COURT @INTERMEDIATE 3 HOUR@ 8 COURT @ ULTRASPORT CENTRE](https://reclub.co/m/XH3VV0) | Selangor / Klang Valley — Selayang | Ultra Sports Center - 168 Park Mall Selayang | Intermediate (3.0–3.49) | 3.00 | 30.00 | 10.00 |
| 2026-12-17 (Thu) | 9:00 PM | [2.5+ INTERMEDIATE SPARRING HYPRGROUND CYBERJAYA [BSC] 6 PER COURT](https://reclub.co/m/XW0BP5) | Selangor / Klang Valley — Cyberjaya | Hyprground Pickleball Cyberjaya | Low Intermediate (2.5–2.99) | 2.00 | 25.00 | 12.50 |
| 2026-12-17 (Thu) | 9:00 PM | [TPB Rally social game \| 2 Hours 🏴‍☠️🏴‍☠️](https://reclub.co/m/YI1DWK) | Selangor / Klang Valley — Selayang | KL Pickleball Club @ TBG Mall | Open / All Levels / Unspecified | 2.00 | 22.00 | 11.00 |
| 2026-12-17 (Thu) | 9:00 PM | [(RM19) ALL LEVELS ARE WELCOME 🔥](https://reclub.co/m/YK0HF0) | KL City — Chow Kit | The Hood | Open / All Levels / Unspecified | 2.00 | 19.00 | 9.50 |
| 2026-12-17 (Thu) | 9:00 PM | [-QUE- 9️⃣PM[3Hours] 💃🏻Santai Malam🕺🎊Lucky Draw🎊 🥒Dink GBK x Franklin Malaysia 🥒](https://reclub.co/m/ZHT6OD) | KL City — Kuala Lumpur | Slk Sport Center | Open / All Levels / Unspecified | 3.00 | 22.00 | 7.33 |
| 2026-12-17 (Thu) | 9:30 PM | [[RM13\|2Hours] PP Thursday Night](https://reclub.co/m/88BO2D) | Selangor / Klang Valley — Klang | The Roof Futsal and Pickleball | Open / All Levels / Unspecified | 2.00 | 13.00 | 6.50 |
| 2026-12-17 (Thu) | 9:30 PM | [OPEN PLAY PICKLE (DRILL + SOCIAL)](https://reclub.co/m/DM5HFI) | KL City — Dutamas / Solaris | Picklestop | Beginner (<2.5) | 3.00 | 13.00 | 4.33 |
| 2026-12-17 (Thu) | 9:30 PM | [3HR Thursday Dink & Sweat.](https://reclub.co/m/U8XOJ5) | Selangor / Klang Valley — Subang Jaya | Cross court | Open / All Levels / Unspecified | 3.00 | 22.00 | 7.33 |
| 2026-12-17 (Thu) | 9:55 PM | [[RM15/2hrs] CHDL Tournament Players Sparring Session.](https://reclub.co/m/4QYHEF) | Selangor / Klang Valley — Subang Jaya | The Lakeview Club | Open / All Levels / Unspecified | 2.00 | 15.00 | 7.50 |
| 2026-12-17 (Thu) | 9:55 PM | [【2HR RM18】LADIES RM8 only! RPM JADE PADDLE TEST👑KING COURT CHALLENGE 👑](https://reclub.co/m/FQB3K4) | Selangor / Klang Valley — Petaling Jaya | The Backyard Pickleball | Open / All Levels / Unspecified | 2.00 | 18.00 | 9.00 |
| 2026-12-17 (Thu) | 10:00 PM | [🌟THU 3HRS RM25🌟 INTERMEDIATE SOCIAL GAME 3 COURTS AT PICKLE VIBE KEPONG](https://reclub.co/m/40VW40) | KL City — Kepong | The Pickle Vibe @ Kepong | Intermediate (3.0–3.49) | 3.00 | 25.00 | 8.33 |
| 2026-12-17 (Thu) | 10:00 PM | [Thursday Social Meet](https://reclub.co/m/EAWL6V) | KL City — Setiawangsa / Keramat | Ampang Racquet Club (Arc) | Open / All Levels / Unspecified | 2.00 | 26.00 | 13.00 |
| 2026-12-17 (Thu) | 10:00 PM | [1-to-1 Private Coaching @ KL/PJ Area](https://reclub.co/m/K5VJH3) | KL City — Kuala Lumpur | Kuala Lumpur | Open / All Levels / Unspecified | 1.00 | 100.00 | 100.00 |
| 2026-12-17 (Thu) | 10:00 PM | [[TOFU × 91 \| EXTEND!] 🌸 EESOY × 11SIX24 × LIFETIME 🌸](https://reclub.co/m/LHYHRM) | Selangor / Klang Valley — Subang Jaya | 91 Pickle Ball Club House | Open / All Levels / Unspecified | 1.50 | 20.00 | 13.33 |
| 2026-12-17 (Thu) | 10:00 PM | [Thu 10PM BALL MACHINE DRILLING SESSION @ Pickle Vibe Kepong](https://reclub.co/m/LSM7J3) | KL City — Kepong | The Pickle Vibe @ Kepong | Open / All Levels / Unspecified | 2.00 | 65.00 | 32.50 |
| 2026-12-18 (Fri) | 6:45 AM | [🔥DUPR🔥RM10🔥KL SENTUL - PICKLE DEPOT](https://reclub.co/m/S8MDQR) | KL City — Sentul | Pickle Depot | Open / All Levels / Unspecified | 2.00 | 10.00 | 5.00 |
| 2026-12-18 (Fri) | 6:55 AM | [🌞🪜[RM12/15/19] 2/3/4 HRS LADDER GAME CHALLENGE 💥💦](https://reclub.co/m/YZZ41F) | KL City — Bukit Jalil | Pickle Pop Club @ Bukit Jalil | Open / All Levels / Unspecified | 4.00 | 19.00 | 4.75 |
| 2026-12-18 (Fri) | 7:00 AM | [🔥RM6🔥PicklePagi - GLENMARIE Pickle Nation](https://reclub.co/m/0B0UJM) | Selangor / Klang Valley — Shah Alam | Pickle Nation Malaysia | Open / All Levels / Unspecified | 2.00 | 6.00 | 3.00 |
| 2026-12-18 (Fri) | 7:00 AM | [🎾 [Selkirk] Guided Drills Session with JT @ Lake View 🎾](https://reclub.co/m/1L5L5C) | Selangor / Klang Valley — Subang Jaya | The Lakeview Club | Intermediate (3.0–3.49) | 2.00 | 30.00 | 15.00 |
| 2026-12-18 (Fri) | 7:00 AM | [🔥RM6🔥PicklePagi - AMPANG Cave by PP](https://reclub.co/m/2IGM6F) | KL City — Kuala Lumpur | Cave by PP Club | Open / All Levels / Unspecified | 2.00 | 6.00 | 3.00 |
| 2026-12-18 (Fri) | 7:00 AM | [🔥RM6🔥 LET'S PICKLE PAGI @ ALPHA GENZ CLUB, CHERAS. EVERYONE WELCOME.](https://reclub.co/m/3T7I5R) | KL City — Cheras KL | Alpha Genz Club ( Pickleball Sports Centre ) | Open / All Levels / Unspecified | 1.00 | 6.00 | 6.00 |
| 2026-12-18 (Fri) | 7:00 AM | [🔥RM6🔥PicklePagi - PUCHONG Racket Club](https://reclub.co/m/4C2PI1) | Selangor / Klang Valley — Subang Jaya | Racquet Club Puchong "RCP" (Badminton & Pickleball Courts) | Open / All Levels / Unspecified | 2.00 | 6.00 | 3.00 |
| 2026-12-18 (Fri) | 7:00 AM | [【FOCUS DRILLS-CROSS COURT DINK & SPEEDUP】until Master v Coach Jack](https://reclub.co/m/5K8XGU) | KL City — Kuchai Lama | P3 Courts | Low Intermediate (2.5–2.99) | 2.00 | 55.00 | 27.50 |
| 2026-12-18 (Fri) | 7:00 AM | [🔥RM6🔥PicklePagi - CYBERJAYA - SEJIWA SOCIAL CLUB](https://reclub.co/m/6I1WGK) | Selangor / Klang Valley — Cyberjaya | SEJIWA Social Club Pickleball | Open / All Levels / Unspecified | 2.00 | 6.00 | 3.00 |
| 2026-12-18 (Fri) | 7:00 AM | [FRI 7AM ,BALL MACHINE DRILLING SESSION @ Pickle Vibe Kepong](https://reclub.co/m/9H7QWT) | KL City — Kepong | The Pickle Vibe @ Kepong | Open / All Levels / Unspecified | 2.00 | 65.00 | 32.50 |
| 2026-12-18 (Fri) | 7:00 AM | [[7-8/8-9AM] 1-to-1 Private Coaching @ Ampang/KL/P3 Kuchai](https://reclub.co/m/JUX0VV) | KL City — Kuala Lumpur | Kuala Lumpur | Open / All Levels / Unspecified | 1.00 | 125.00 | 125.00 |
| 2026-12-18 (Fri) | 7:00 AM | [RM10 - 3 HOURS - Wake Up! It’s Pickleball Time! (Friday)](https://reclub.co/m/KOBOZF) | Selangor / Klang Valley — Damansara Utama | Starling Pickl3 Town | Open / All Levels / Unspecified | 3.00 | 10.00 | 3.33 |
| 2026-12-18 (Fri) | 7:00 AM | [🔥RM6🔥PicklePagi - PETALING JAYA Backyard](https://reclub.co/m/LI9X5B) | Selangor / Klang Valley — Petaling Jaya | The Backyard Pickleball | Open / All Levels / Unspecified | 2.00 | 6.00 | 3.00 |
| 2026-12-18 (Fri) | 7:00 AM | [🔥RM6🔥PicklePagi - SUBANG AIRPORT GPA](https://reclub.co/m/LK44EC) | Selangor / Klang Valley — Subang Jaya | Grand Pickleball Arena (GPA) | Open / All Levels / Unspecified | 2.00 | 6.00 | 3.00 |
| 2026-12-18 (Fri) | 7:00 AM | [🔥RM6🔥PicklePagi - KLANG PickleBall Valley](https://reclub.co/m/NAA68F) | Selangor / Klang Valley — Klang | Pickleball Valley | Open / All Levels / Unspecified | 2.00 | 6.00 | 3.00 |
| 2026-12-18 (Fri) | 7:00 AM | [🔥RM6🔥PicklePagi - PJ OLD TOWN #BASE Pickle & Padel](https://reclub.co/m/OTAM64) | Selangor / Klang Valley — Petaling Jaya | Base Pickle and Padel | Open / All Levels / Unspecified | 2.00 | 6.00 | 3.00 |
| 2026-12-18 (Fri) | 7:00 AM | [🔥RM6🔥PicklePagi - CYBERJAYA Pickle Garden @ CVR](https://reclub.co/m/PQLGPG) | Selangor / Klang Valley — Cyberjaya | Pickle Garden @ CVR | Open / All Levels / Unspecified | 2.00 | 6.00 | 3.00 |
| 2026-12-18 (Fri) | 7:00 AM | [🔥RM6🔥PicklePagi - KL SENTUL Pickle Depot](https://reclub.co/m/SD08XU) | KL City — Sentul | Pickle Depot | Open / All Levels / Unspecified | 2.00 | 6.00 | 3.00 |
| 2026-12-18 (Fri) | 7:00 AM | [🔥RM6🔥PicklePagi - USJ SUBANG JAYA - PICKLE TIME](https://reclub.co/m/T169LU) | Selangor / Klang Valley — Subang Jaya | Pickletime | Open / All Levels / Unspecified | 2.00 | 6.00 | 3.00 |
| 2026-12-18 (Fri) | 7:55 AM | [🌞🪜[RM15/RM19] 2/3 HRS LADDER GAME CHALLENGE💥💦](https://reclub.co/m/MDX2EM) | KL City — Bukit Jalil | Pickle Pop Club @ Bukit Jalil | Open / All Levels / Unspecified | 3.00 | 19.00 | 6.33 |
| 2026-12-18 (Fri) | 8:00 AM | [[🎾TOMAZ] Friday Rise and Shine Pickle with TOMAZ ☀️](https://reclub.co/m/0NZTUF) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Open / All Levels / Unspecified | 2.00 | 11.00 | 5.50 |
| 2026-12-18 (Fri) | 8:00 AM | [(PJ) Friday Morning Social Games (LT ball)](https://reclub.co/m/3KHO3L) | Selangor / Klang Valley — Petaling Jaya | First Shot Pickleball | Open / All Levels / Unspecified | 2.00 | 18.00 | 9.00 |
| 2026-12-18 (Fri) | 8:00 AM | [RM10 Social game Wed 8am Pickle Royal x Protech XP (free parking) Indoor Court](https://reclub.co/m/YZ9U6F) | Selangor / Klang Valley — Tropicana | Pickle Royal, LG Sports Wing at Tropicana Clubhouse | Open / All Levels / Unspecified | 2.00 | 10.00 | 5.00 |
| 2026-12-18 (Fri) | 8:55 AM | [🌞🪜[RM15] 2 HRS LADDER GAME CHALLENGE 💥💦](https://reclub.co/m/TFU9EV) | KL City — Bukit Jalil | Pickle Pop Club @ Bukit Jalil | Open / All Levels / Unspecified | 2.00 | 15.00 | 7.50 |
| 2026-12-18 (Fri) | 8:55 AM | [Friday Social And Challenge Court - Win It , Own It , Stay On ‼️](https://reclub.co/m/VL7F3M) | KL City — Dutamas / Solaris | Picklestop | Open / All Levels / Unspecified | 4.00 | 15.00 | 3.75 |
| 2026-12-18 (Fri) | 9:00 AM | [☀️ Tomaz❗️3 Hours ❗️RM20❗️ Intermediate & Social Game❗️ Sweat💦 GaoGao‼️🍭](https://reclub.co/m/3HFTTC) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Open / All Levels / Unspecified | 3.00 | 20.00 | 6.67 |
| 2026-12-18 (Fri) | 9:00 AM | [[3HR RM20]☀️ JASON'S FRIDAY MORNING SOCIAL KAKIS ☀️ BUKIT JALIL](https://reclub.co/m/5D69A9) | KL City — Bukit Jalil | Pickle Pop Club @ Bukit Jalil | Open / All Levels / Unspecified | 3.00 | 20.00 | 6.67 |
| 2026-12-18 (Fri) | 9:00 AM | [FUNDAMENTALS COACHING \| RPO Coach \| The Hood🏓🏓](https://reclub.co/m/A92I8O) | KL City — Chow Kit | The Hood | Open / All Levels / Unspecified | 2.00 | 220.00 | 110.00 |
| 2026-12-18 (Fri) | 9:00 AM | [‼️Pickle Yoga Inner Energy Transmission Private Coaching Session ‼️power by KK NG](https://reclub.co/m/AB84LC) | Selangor / Klang Valley — Ampang Selangor | Apex Pickleball | Low Intermediate (2.5–2.99) | 2.00 | 500.00 | 250.00 |
| 2026-12-18 (Fri) | 9:00 AM | [2 HRS \| MIXED \| TEALIVE x AWAN CREW EMPIRE x PICKLEPOSSE x ATHPICK](https://reclub.co/m/ABB50G) | Selangor / Klang Valley — Cyberjaya | Hyprground Pickleball Cyberjaya | Open / All Levels / Unspecified | 2.00 | 15.00 | 7.50 |
| 2026-12-18 (Fri) | 9:00 AM | [RM13🔥3HRS INTERMEDIATE SOCIAL GAMES WITH PICKLE BUDDIES CLUB](https://reclub.co/m/BA2W0I) | Selangor / Klang Valley — Seri Kembangan | Pickld | Intermediate (3.0–3.49) | 3.00 | 13.00 | 4.33 |
| 2026-12-18 (Fri) | 9:00 AM | [🔥[3 HOURS] EXPLOSIVE: ELITE MORNING DRILL & TRAINING🔥](https://reclub.co/m/G9OZB9) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Low Intermediate (2.5–2.99) | 3.00 | 60.00 | 20.00 |
| 2026-12-18 (Fri) | 9:00 AM | [[RM100*] 1-to-1 Private Coaching @ P3 Kuchai](https://reclub.co/m/HQ1BKZ) | KL City — Kuchai Lama | P3 Courts | Open / All Levels / Unspecified | 1.00 | 130.00 | 130.00 |
| 2026-12-18 (Fri) | 9:00 AM | [[HSP] FRI-YAY SOCIAL PLAY 🏓 @ GRAND RALLY, SHAH ALAM X AETHERION](https://reclub.co/m/IMCX6M) | Selangor / Klang Valley — Shah Alam | Grand Rally Pickleball Shah Alam | Open / All Levels / Unspecified | 3.00 | 20.00 | 6.67 |
| 2026-12-18 (Fri) | 9:00 AM | [Friday Open Play (Nasi Lemak Additional RM5) @ SEJIWA Social Club](https://reclub.co/m/NFS1WJ) | Selangor / Klang Valley — Cyberjaya | SEJIWA Social Club Pickleball | Open / All Levels / Unspecified | 3.00 | 15.00 | 5.00 |
| 2026-12-18 (Fri) | 9:00 AM | [🏓[KL - INTENSE SESSION 💦] : TRAINING LAB WITH TMTP🏓](https://reclub.co/m/UXLKOK) | Selangor / Klang Valley — Ampang Selangor | Apex Pickleball | Low Intermediate (2.5–2.99) | 2.00 | 50.00 | 25.00 |
| 2026-12-18 (Fri) | 9:00 AM | [[RM22] FRI AM SOCIAL [AIRCOND \| 3HRS] ALL LEVELS @ THE HOOD \| Lifetime LT48 PRO 🏓✨](https://reclub.co/m/V50CZC) | KL City — Chow Kit | The Hood | Open / All Levels / Unspecified | 3.00 | 22.00 | 7.33 |
| 2026-12-18 (Fri) | 9:55 AM | [🔥【0-0-2】6 persons / court @ Reserve KD, 10am-12pm powered by LUZZ](https://reclub.co/m/3NBV2N) | Selangor / Klang Valley — Kota Damansara | Reserve Pickle & Padel | Low Intermediate (2.5–2.99) | 2.00 | 18.00 | 9.00 |
| 2026-12-18 (Fri) | 9:55 AM | [🔥Club Member RM15🔥[3Hrs] Social Game With Pickle&Chill](https://reclub.co/m/7IY3Z3) | Selangor / Klang Valley — Puchong | Pickle Wave | Open / All Levels / Unspecified | 3.00 | 18.00 | 6.00 |
| 2026-12-18 (Fri) | 9:55 AM | [💥RM14🔥TGIF SPECIAĹ - BEGINNERS WELCOME - ALL LEVEL](https://reclub.co/m/EIIRPE) | KL City — Cheras KL | Alpha Genz Club ( Pickleball Sports Centre ) | Open / All Levels / Unspecified | 3.00 | 14.00 | 4.67 |
| 2026-12-18 (Fri) | 9:55 AM | [[RM10-2 Hours💥☀️Open Play 🌈] “Group Therapy Episode #161” Get Together](https://reclub.co/m/HZSDC5) | KL City — Chow Kit | The Hood | Open / All Levels / Unspecified | 2.00 | 10.00 | 5.00 |
| 2026-12-18 (Fri) | 9:55 AM | [🔥0-0-2【RM 16】6 persons / court @ Hypr Kuchai 10am-12pm powered by LUZZ](https://reclub.co/m/SU9VMV) | KL City — Kuchai Lama | Hyprground Courtyard Kuchai Lama | Low Intermediate (2.5–2.99) | 2.50 | 16.00 | 6.40 |
| 2026-12-18 (Fri) | 9:55 AM | [Rm10 @3hrs Friday Pickle with KC🎉🎉🎉](https://reclub.co/m/YDC6K3) | Selangor / Klang Valley — Seri Kembangan | Double Bounce Balakong (Dbb) | Open / All Levels / Unspecified | 3.00 | 10.00 | 3.33 |
| 2026-12-18 (Fri) | 10:00 AM | [🥎🍳 Kitch’n Club / Social Ladder / 2-Hour / RM20](https://reclub.co/m/3JYRB6) | Selangor / Klang Valley — Petaling Jaya | The Kitch’n Club | Open / All Levels / Unspecified | 2.00 | 20.00 | 10.00 |
| 2026-12-18 (Fri) | 10:00 AM | [(New flooring) RM 15 3H Social Fun Game 🥩🍗🍖🔥](https://reclub.co/m/4OCFWD) | Selangor / Klang Valley — USJ | Sky Park @ One City Usj | Open / All Levels / Unspecified | 3.00 | 15.00 | 5.00 |
| 2026-12-18 (Fri) | 10:00 AM | [Fri 10AM BALL MACHINE DRILLING SESSION @ Pickle Vibe Kepong](https://reclub.co/m/5Z0BGU) | KL City — Kepong | The Pickle Vibe @ Kepong | Open / All Levels / Unspecified | 2.00 | 65.00 | 32.50 |
| 2026-12-18 (Fri) | 10:00 AM | [SaintzPB Competitive Play + 1 KING Court <4 courts> @Brio IPC](https://reclub.co/m/90V2JK) | Selangor / Klang Valley — Mutiara Damansara | Brio Social Club - IPC Shopping Centre Mutiara Damansara | Open / All Levels / Unspecified | 2.00 | 20.00 | 10.00 |
| 2026-12-18 (Fri) | 10:00 AM | [PREMEO MORNING SESSION](https://reclub.co/m/G3WW7E) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Open / All Levels / Unspecified | 2.00 | 20.00 | 10.00 |
| 2026-12-18 (Fri) | 10:00 AM | [[RM100*] 1-to-1 Private Coaching @ P3 Kuchai](https://reclub.co/m/KMDGXR) | KL City — Kuchai Lama | P3 Courts | Open / All Levels / Unspecified | 1.00 | 130.00 | 130.00 |
| 2026-12-18 (Fri) | 10:00 AM | [1 ON 2 PRIVATE COACHING [COACH AU YONG]](https://reclub.co/m/R6TR4Z) | KL City — Setapak | Connect 22 Racquet Club | Open / All Levels / Unspecified | 2.00 | — | — |
| 2026-12-18 (Fri) | 11:00 AM | [Non Stop Drills with Josh Jenkins](https://reclub.co/m/55CO14) | KL City — Kuala Lumpur | The Backyard Training | Open / All Levels / Unspecified | 2.00 | 80.00 | 40.00 |
| 2026-12-18 (Fri) | 11:00 AM | [[RM100*] 1-to-1 Private Coaching @ P3 Kuchai](https://reclub.co/m/78S3L0) | KL City — Kuchai Lama | P3 Courts | Open / All Levels / Unspecified | 1.00 | 130.00 | 130.00 |
| 2026-12-18 (Fri) | 11:00 AM | [GUIDED DRILLS \| RPO Coach \| PEAKY MILL \| THE HOOD 🎯 🏓](https://reclub.co/m/N50GPX) | KL City — Chow Kit | The Hood | Open / All Levels / Unspecified | 2.00 | 60.00 | 30.00 |
| 2026-12-18 (Fri) | 11:00 AM | [[RM20] Meldak Guided Drill 4/5pax per court Advance Beginner and Intermediate with 60 balls](https://reclub.co/m/Q2AF3Y) | Selangor / Klang Valley — Shah Alam | Grand Rally Pickleball Shah Alam | Intermediate (3.0–3.49) | 2.00 | 20.00 | 10.00 |
| 2026-12-18 (Fri) | 11:00 AM | [【3HRS \| PRIVATE EVENT】🎉X’MAS PARTY + COMPETITIVE GAME💥](https://reclub.co/m/WB5L2S) | Selangor / Klang Valley — Petaling Jaya | First Shot Pickleball | Low Intermediate (2.5–2.99) | 3.00 | 55.00 | 18.33 |
| 2026-12-18 (Fri) | 12:00 PM | [FRI NOON INTERMEDIATE SESSION @ HYPR S19](https://reclub.co/m/B683H5) | Selangor / Klang Valley — Petaling Jaya | Hyprground Pickleball S19 | Intermediate (3.0–3.49) | 2.00 | 18.00 | 9.00 |
| 2026-12-18 (Fri) | 12:00 PM | [1-to-1 Private Coaching @ Ampang/KL/P3 Kuchai](https://reclub.co/m/N787A7) | KL City — Kuala Lumpur | Kuala Lumpur | Open / All Levels / Unspecified | 1.00 | 110.00 | 110.00 |
| 2026-12-18 (Fri) | 12:00 PM | [PLAYA PARC SUBANG – PERFORMANCE DRILLS WITH KHOO (2 HOURS)](https://reclub.co/m/V9QP7Z) | Selangor / Klang Valley — Petaling Jaya | PLAYA Racquet Club@ Parc Subang | Low Intermediate (2.5–2.99) | 2.00 | 200.00 | 100.00 |
| 2026-12-18 (Fri) | 1:00 PM | [TNP 3H 1pm Intermediate with Franklin 🇲🇾](https://reclub.co/m/023AFR) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Low Intermediate (2.5–2.99) | 3.00 | 20.00 | 6.67 |
| 2026-12-18 (Fri) | 1:00 PM | [RM99 DAILY AFTERNOON MEMBERSHIP PASS (VIP ACCESS)](https://reclub.co/m/9WA982) | KL City — Dutamas / Solaris | Picklestop | Open / All Levels / Unspecified | 6.00 | 15.00 | 2.50 |
| 2026-12-18 (Fri) | 1:00 PM | [FUNDAMENTALS COACHING \| RPO Coach \| The Hood🏓🏓](https://reclub.co/m/BLRT65) | KL City — Chow Kit | The Hood | Open / All Levels / Unspecified | 2.00 | 220.00 | 110.00 |
| 2026-12-18 (Fri) | 1:00 PM | [🙂RM12‼️Ladies DUPR Game 🔆 91 USJ (Friday 1pm) 🌟 All Levels ❤️ 🙂 Happy Dinkers 🙂](https://reclub.co/m/EK9CHO) | Selangor / Klang Valley — USJ | 91 Sports Arena | Intermediate (3.0–3.49) | 2.00 | 12.00 | 6.00 |
| 2026-12-18 (Fri) | 1:00 PM | [1-4PM (VVIP 1,2,7,8) 🥒 🏆 Winner Vs Winner 🍳 social🏀 Tomaz](https://reclub.co/m/RPFMSC) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Open / All Levels / Unspecified | 3.00 | 20.00 | 6.67 |
| 2026-12-18 (Fri) | 1:00 PM | [🙂RM18🔥DUPR Game ⭐ 91 USJ (Friday 1pm) ♥️ All Levels 🙂 Happy Dinkers 🙂](https://reclub.co/m/SC6E45) | Selangor / Klang Valley — USJ | 91 Sports Arena | Open / All Levels / Unspecified | 2.00 | 18.00 | 9.00 |
| 2026-12-18 (Fri) | 1:00 PM | [💥RM10💥3 HOURS💥 Pickle Nation Open Play 💥](https://reclub.co/m/U33VFW) | Selangor / Klang Valley — Shah Alam | Pickle Nation Malaysia | Open / All Levels / Unspecified | 3.00 | 10.00 | 3.33 |
| 2026-12-18 (Fri) | 1:55 PM | [【3HR RM15】 RPM JADE PADDLE TEST 🌴7/COURT AFTERNOON SESSION 🌴](https://reclub.co/m/B1B3LU) | Selangor / Klang Valley — Petaling Jaya | The Backyard Pickleball | Open / All Levels / Unspecified | 3.00 | 15.00 | 5.00 |
| 2026-12-18 (Fri) | 2:00 PM | [Drilling/Practice Sessions](https://reclub.co/m/B9B8BG) | Selangor / Klang Valley — Petaling Jaya | DINK2 Pickleball courts | Open / All Levels / Unspecified | 2.00 | 35.00 | 17.50 |
| 2026-12-18 (Fri) | 2:00 PM | [Fri 2PM BALL MACHINE DRILLING SESSION @ Pickle Vibe Kepong](https://reclub.co/m/CH5KKV) | KL City — Kepong | The Pickle Vibe @ Kepong | Open / All Levels / Unspecified | 2.00 | 65.00 | 32.50 |
| 2026-12-18 (Fri) | 2:00 PM | [Ultras Social Intermediate Session @First Shot](https://reclub.co/m/LHTJZQ) | Selangor / Klang Valley — Petaling Jaya | First Shot Pickleball | Intermediate (3.0–3.49) | 2.00 | 22.00 | 11.00 |
| 2026-12-18 (Fri) | 2:30 PM | [[First Trial• RM10] Coaching+Drilling (Speed up & Counter) @THEPICKLEHUB](https://reclub.co/m/ABHOKP) | Selangor / Klang Valley — Cheras Selangor | The Pickle Hub | Open / All Levels / Unspecified | 2.00 | 50.00 | 25.00 |
| 2026-12-18 (Fri) | 2:55 PM | [[Advance] Non Stop Drills](https://reclub.co/m/3I5CIF) | KL City — Kuala Lumpur | The Backyard Training | Intermediate (3.0–3.49) | 2.00 | 110.00 | 55.00 |
| 2026-12-18 (Fri) | 2:55 PM | [🏓🥎 DAILY PICKLEBALL SESSION‼️[RM15/3HRS 3-6PM FRI-YAY🎉 SOCIAL] X FRANKLIN MY](https://reclub.co/m/M1STDE) | KL City — Cheras KL | Alpha Genz Club ( Pickleball Sports Centre ) | Open / All Levels / Unspecified | 3.00 | 15.00 | 5.00 |
| 2026-12-18 (Fri) | 3:00 PM | [Non Stop Drills with Josh Jenkins](https://reclub.co/m/220ZAO) | KL City — Kuala Lumpur | The Backyard Training | Open / All Levels / Unspecified | 2.00 | 80.00 | 40.00 |
| 2026-12-18 (Fri) | 3:00 PM | [FUNDAMENTALS COACHING \| RPO Coach \| The Hood🏓🏓](https://reclub.co/m/66OFLS) | KL City — Chow Kit | The Hood | Open / All Levels / Unspecified | 2.00 | 220.00 | 110.00 |
| 2026-12-18 (Fri) | 3:00 PM | [🙂DUPR Game 🌟 (Friday 3pm) ♥️ All Levels 🙂 Happy Dinkers 🙂](https://reclub.co/m/GPODBI) | Selangor / Klang Valley — USJ | 91 Sports Arena | Open / All Levels / Unspecified | 2.00 | 18.00 | 9.00 |
| 2026-12-18 (Fri) | 3:00 PM | [[RM20] Meldak Guided Drill 4/5pax per court Advance Beginner and Intermediate with 60 balls](https://reclub.co/m/KJL4LO) | Selangor / Klang Valley — Shah Alam | Grand Rally Pickleball Shah Alam | Intermediate (3.0–3.49) | 2.00 | 20.00 | 10.00 |
| 2026-12-18 (Fri) | 3:00 PM | [Art Of Games (Sparring and Training Awakening)](https://reclub.co/m/L89PNZ) | Selangor / Klang Valley — Kajang | Jomplay arena | Open / All Levels / Unspecified | 4.00 | 13.00 | 3.25 |
| 2026-12-18 (Fri) | 3:00 PM | [Xmas party ! Free Beer 🍺/ fruit juice, @ Ajak PickleGround](https://reclub.co/m/LFQ0ML) | Selangor / Klang Valley — Petaling Jaya | Ajak PickleGround | Open / All Levels / Unspecified | 3.00 | 78.00 | 26.00 |
| 2026-12-18 (Fri) | 4:00 PM | [FRI 4PM BALL MACHINE DRILLING SESSION @ Pickle Vibe Kepong](https://reclub.co/m/H69Y6N) | KL City — Kepong | The Pickle Vibe @ Kepong | Open / All Levels / Unspecified | 2.00 | 65.00 | 32.50 |
| 2026-12-18 (Fri) | 5:00 PM | [💚 Friday Socialssss 💚 Grand Rally @Shah Alam (Friday 5pm) 🌟 All levels](https://reclub.co/m/1SS9AU) | Selangor / Klang Valley — Shah Alam | Grand Rally Pickleball Shah Alam | Open / All Levels / Unspecified | 2.00 | 15.00 | 7.50 |
| 2026-12-18 (Fri) | 5:00 PM | [[PBX][VIP Court & Court 1] Fri-Yay Competitive @ Hyperground. Let’s BOOM!💥](https://reclub.co/m/HKN7IQ) | Selangor / Klang Valley — Cyberjaya | Hyprground Pickleball Cyberjaya | Low Intermediate (2.5–2.99) | 2.00 | 21.00 | 10.50 |
| 2026-12-18 (Fri) | 5:00 PM | [[RM10] Meldak Social Play All Level Can Join](https://reclub.co/m/NT98W8) | Selangor / Klang Valley — Shah Alam | Grand Rally Pickleball Shah Alam | Open / All Levels / Unspecified | 2.00 | 10.00 | 5.00 |
| 2026-12-18 (Fri) | 5:00 PM | [‼️Road to 4.25++ RM 39.88 FOR 3.5 HOURs sparring session with Team Kaleido](https://reclub.co/m/RYKE2E) | Selangor / Klang Valley — Ampang Selangor | Apex Pickleball | Intermediate (3.0–3.49) | 3.00 | 39.88 | 13.29 |
| 2026-12-18 (Fri) | 5:00 PM | [[2HR][RM30][ALL LEVEL][OPEN PLAY] Happy Hour Energizer!](https://reclub.co/m/X5HCS1) | KL City — Damansara Heights | The Pxp Pickleball Club | Open / All Levels / Unspecified | 2.00 | 30.00 | 15.00 |
| 2026-12-18 (Fri) | 5:00 PM | [TNP 3H 5pm Intermediate with Franklin 🇲🇾](https://reclub.co/m/YL8N0K) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Intermediate (3.0–3.49) | 3.00 | 29.00 | 9.67 |
| 2026-12-18 (Fri) | 5:55 PM | [【3HR RM20】 RPM JADE PADDLE TEST🌴AFTER WORK SOCIAL🌴](https://reclub.co/m/5G4002) | Selangor / Klang Valley — Petaling Jaya | The Backyard Pickleball | Open / All Levels / Unspecified | 3.00 | 20.00 | 6.67 |
| 2026-12-18 (Fri) | 6:00 PM | [KL \| RM18 💸 3HR ⚡ LADDER GAME @ Hyprground Kuchai Lama](https://reclub.co/m/1JAEKZ) | KL City — Kuchai Lama | Hyprground Courtyard Kuchai Lama | Low Intermediate (2.5–2.99) | 3.00 | 18.00 | 6.00 |
| 2026-12-18 (Fri) | 6:00 PM | [Share court fee](https://reclub.co/m/1KX6R7) | Selangor / Klang Valley — Puchong | Pickle Wave | Open / All Levels / Unspecified | 2.00 | — | — |
| 2026-12-18 (Fri) | 6:00 PM | [(RM 18❗️) 3HR 6-9pm❄️FRIDAY SOCIAL FUN PLAY🥒 @Hyprground Sg Buloh](https://reclub.co/m/4YXIK0) | Selangor / Klang Valley — Shah Alam | Hyprground Sungai Buloh | Low Intermediate (2.5–2.99) | 3.00 | 18.00 | 6.00 |
| 2026-12-18 (Fri) | 6:00 PM | [Christmas Potluck at SPT](https://reclub.co/m/EUDDOM) | Selangor / Klang Valley — Damansara Utama | Starling Pickl3 Town | Open / All Levels / Unspecified | 6.00 | 35.00 | 5.83 |
| 2026-12-18 (Fri) | 6:00 PM | [(RM 15❗️) 2HR 6-8pm❄️ FRIDAY ADDITIONAL COURT SOCIAL FUN PLAY🥒 @Hyprground Sg Buloh](https://reclub.co/m/HT92X6) | Selangor / Klang Valley — Shah Alam | Hyprground Sungai Buloh | Low Intermediate (2.5–2.99) | 2.00 | 15.00 | 7.50 |
| 2026-12-18 (Fri) | 6:00 PM | [2.75 6.5pax/court PJ Intermediate game x PROTECH XP](https://reclub.co/m/SP5FEP) | Selangor / Klang Valley — Petaling Jaya | Hyprground Pickleball S19 | Low Intermediate (2.5–2.99) | 2.00 | 25.00 | 12.50 |
| 2026-12-18 (Fri) | 7:00 PM | [[FRIDAY SOCIAL] Sejiwa VIP then Court x \| 2hrs](https://reclub.co/m/FWFOVO) | Selangor / Klang Valley — Cyberjaya | SEJIWA Social Club Pickleball | Low Intermediate (2.5–2.99) | 2.00 | 23.00 | 11.50 |
| 2026-12-18 (Fri) | 7:00 PM | [Fast & Furious 3.5+ Session](https://reclub.co/m/VMNJA5) | Selangor / Klang Valley — Petaling Jaya | Hyprground Pickleball S19 | Advanced (3.5+) | 2.00 | 26.00 | 13.00 |
| 2026-12-18 (Fri) | 7:55 PM | [🎅 18/12 CHALLENGE SANTA – CHRISTMAS PICKLEBALL SPECIAL 🎄 LAST GAME HOST IN 2026](https://reclub.co/m/7YE7UU) | Selangor / Klang Valley — Shah Alam | Hyprground Sungai Buloh | Low Intermediate (2.5–2.99) | 3.00 | 28.00 | 9.33 |
| 2026-12-18 (Fri) | 7:55 PM | [18Dec🎄 Christmas Lucky Draws Event](https://reclub.co/m/AF7MTF) | Selangor / Klang Valley — Subang Jaya | 91 Pickle Ball Club House | Open / All Levels / Unspecified | 5.00 | 120.00 | 24.00 |
| 2026-12-18 (Fri) | 7:55 PM | [🎾🔥(RM22/3HR/4COURTS) RALLY INTO WEEKEND FRIDAY SOCIAL GAME. ALL WELCOME](https://reclub.co/m/BXDE8W) | KL City — Cheras KL | Alpha Genz Club ( Pickleball Sports Centre ) | Open / All Levels / Unspecified | 3.00 | 22.00 | 7.33 |
| 2026-12-18 (Fri) | 7:55 PM | [（3HRS） RM 25 & TGIF GAME](https://reclub.co/m/H2AXPF) | Selangor / Klang Valley — Shah Alam | Empire Pickle Club @ Kemuning Utama | Intermediate (3.0–3.49) | 3.00 | 25.00 | 8.33 |
| 2026-12-18 (Fri) | 7:55 PM | [GPA \|3 HRS\| 🎾INTENSE PRO🎾 [RM30](8-11pm+) [ 2.75-3.5] Intermediate Social Game](https://reclub.co/m/HU8VMZ) | Selangor / Klang Valley — Subang Jaya | Grand Pickleball Arena (GPA) | Low Intermediate (2.5–2.99) | 3.00 | 30.00 | 10.00 |
| 2026-12-18 (Fri) | 7:55 PM | [(3Hrs) - BASE no beginner with competitive play #128 powered by Arronax](https://reclub.co/m/IPG9RL) | Selangor / Klang Valley — Petaling Jaya | Base - Pickleball & Padel Club | Low Intermediate (2.5–2.99) | 3.00 | 30.00 | 10.00 |
| 2026-12-18 (Fri) | 7:55 PM | [🔥[3HRS \| 2.5+] 🎉TGIF KUCHAI LAMA INTERMEDIATE & ADV BEGINNER SOCIAL GAME✨🎉❌🌚](https://reclub.co/m/TV8G09) | KL City — Kuchai Lama | Hyprground Courtyard Kuchai Lama | Low Intermediate (2.5–2.99) | 3.00 | 33.00 | 11.00 |
| 2026-12-18 (Fri) | 7:55 PM | [3H Competitive Social Game x DOUBLE A](https://reclub.co/m/U8M4V7) | Selangor / Klang Valley — Cheras Selangor | The Pickle Hub | Open / All Levels / Unspecified | 3.00 | 26.00 | 8.67 |
| 2026-12-18 (Fri) | 7:55 PM | [[RM24] 🔥 3-Hours KING’s COURT + INTERMEDIATE Social Game 🔥 \| Mello x Franklin Malaysia](https://reclub.co/m/YRYNDN) | Selangor / Klang Valley — Subang Jaya | The Pickle Fence – Indoor Pickleball Court in Subang Jaya | Intermediate (3.0–3.49) | 3.00 | 24.00 | 8.00 |
| 2026-12-18 (Fri) | 8:00 PM | [[RCP 3hrs RM25 5 courts] Competitive and Casual Game 🔥 @ Racquet Club Puchong](https://reclub.co/m/07ZXVO) | Selangor / Klang Valley — Puchong | Racquet Club Puchong | Open / All Levels / Unspecified | 3.00 | 25.00 | 8.33 |
| 2026-12-18 (Fri) | 8:00 PM | [🙂RM22🔥Social Game ⭐ First Shot (Friday 8pm) ❤️ All Levels 🙂 Happy Dinkers 🙂](https://reclub.co/m/0BYF84) | Selangor / Klang Valley — Petaling Jaya | First Shot Pickleball | Open / All Levels / Unspecified | 2.00 | 22.00 | 11.00 |
| 2026-12-18 (Fri) | 8:00 PM | [🦄 3 Hour social Game! Training court @Tomaz Pickleball](https://reclub.co/m/0ZN448) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Open / All Levels / Unspecified | 3.00 | 22.00 | 7.33 |
| 2026-12-18 (Fri) | 8:00 PM | [💥 [2.75+ \| 3hrs] Intermediate Competitive Game at PJ Collective](https://reclub.co/m/1EK08L) | Selangor / Klang Valley — Petaling Jaya | PJ Collective | Low Intermediate (2.5–2.99) | 3.00 | 36.00 | 12.00 |
| 2026-12-18 (Fri) | 8:00 PM | [🏓[XPC FRIDAY] 👑 Road to the Crown \| Advanced](https://reclub.co/m/2KDRX2) | Selangor / Klang Valley — Subang Jaya | MonsterBall Social Club | Advanced (3.5+) | 3.50 | 35.00 | 10.00 |
| 2026-12-18 (Fri) | 8:00 PM | [🎯 Road to 3.0 Clinic \| Coaching by Patrick \| Max 4 Pax](https://reclub.co/m/2YTD1Y) | Selangor / Klang Valley — Seri Kembangan | Pickle Padel Pop • Balakong | Open / All Levels / Unspecified | 2.00 | 80.00 | 40.00 |
| 2026-12-18 (Fri) | 8:00 PM | [3 hours DOUBLE SOCIAL GAME @GRAND RALLY PICKLEBALL SHAH ALAM](https://reclub.co/m/3FNJXU) | Selangor / Klang Valley — Shah Alam | Grand Rally Pickleball Shah Alam | Low Intermediate (2.5–2.99) | 3.00 | 26.00 | 8.67 |
| 2026-12-18 (Fri) | 8:00 PM | [[6 minutes] 3.0+ 🔥 Challenge the King Court 🔥“LT Ball”(3 hours) By mumu](https://reclub.co/m/42ZWNZ) | KL City — Kuchai Lama | P3 Courts | Intermediate (3.0–3.49) | 3.00 | 33.00 | 11.00 |
| 2026-12-18 (Fri) | 8:00 PM | [[2HRS] 2.75+ INTERMEDIATE INTENSE GAME \| LT48 PRO \|](https://reclub.co/m/503B8Z) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Low Intermediate (2.5–2.99) | 2.00 | 29.00 | 14.50 |
| 2026-12-18 (Fri) | 8:00 PM | [🏆Ladder Game🪜@ Pickleball Valley ➡️ 7pax/court ❌No beginner❌ 💚 PSC x ARRONAX MALAYSIA ❤️](https://reclub.co/m/5YG2C6) | Selangor / Klang Valley — Klang | Pickleball Valley | Beginner (<2.5) | 2.00 | 22.00 | 11.00 |
| 2026-12-18 (Fri) | 8:00 PM | [TGIF 3hrs 2.75+Games 🎾No Stress Let’s Play](https://reclub.co/m/6G6FKE) | Selangor / Klang Valley — Petaling Jaya | PLAYA Racquet Club@ Parc Subang | Low Intermediate (2.5–2.99) | 3.00 | 38.00 | 12.67 |
| 2026-12-18 (Fri) | 8:00 PM | [(3HRS) 【👑 KING COURT UNLIMITED STAY + SOCIAL PLAY】 @ THE BACKYARD 🥒🔥](https://reclub.co/m/9A8KFE) | Selangor / Klang Valley — Petaling Jaya | The Backyard Pickleball | Open / All Levels / Unspecified | 3.00 | 36.00 | 12.00 |
| 2026-12-18 (Fri) | 8:00 PM | [🔥💰16.80 MYR ⏰3.5 HOURS 🔥 FRIDAY NIGHT FEVER 🎾 X Armor Sports Social Session](https://reclub.co/m/DRRRQJ) | Selangor / Klang Valley — Cheras Selangor | Playpoint Sport Centre (Cheras) | Low Intermediate (2.5–2.99) | 3.50 | 16.80 | 4.80 |
| 2026-12-18 (Fri) | 8:00 PM | [🎄 DINK, DRIVE & RESET \| CHRISTMAS MINI GAMES 🎁 \| SNACKS & CHILL SOCIAL PLAY](https://reclub.co/m/EA713R) | Selangor / Klang Valley — Seri Kembangan | THE PICKLE VIBE @ SERI KEMBANGAN | Open / All Levels / Unspecified | 3.00 | 30.00 | 10.00 |
| 2026-12-18 (Fri) | 8:00 PM | [🎅AWA CHRISTMAS 🎄BEST DRESSED & LUCKY DRAW 🎁 x FRANKLIN](https://reclub.co/m/F0ZUDB) | Selangor / Klang Valley — Cheras Selangor | The Pickle Hub | Open / All Levels / Unspecified | 3.00 | 25.00 | 8.33 |
| 2026-12-18 (Fri) | 8:00 PM | [🌲🎅Xmas Social Game🌲🎅 - Free Snack/Drinks + Free Ball + Lucky Draw + Gift Exchange](https://reclub.co/m/F8ES8D) | Selangor / Klang Valley — Seri Kembangan | Double Bounce Balakong (Dbb) | Open / All Levels / Unspecified | 3.00 | 35.00 | 11.67 |
| 2026-12-18 (Fri) | 8:00 PM | [😊DUPR Game ẅ Handicap 🌟 First Shot (Friday 8pm) ♥️ All Levels 🙂 Happy Dinkers 🙂](https://reclub.co/m/GFX6JA) | Selangor / Klang Valley — Petaling Jaya | First Shot Pickleball | Open / All Levels / Unspecified | 2.00 | 29.00 | 14.50 |
| 2026-12-18 (Fri) | 8:00 PM | [2.5⏰ King Court Unlimited Play & Social All Level](https://reclub.co/m/IC94J4) | Selangor / Klang Valley — Tropicana | Ancubic pickle club | Beginner (<2.5) | 2.50 | 18.00 | 7.20 |
| 2026-12-18 (Fri) | 8:00 PM | [5) Let’s drill together ❤️‍🔥Improve Together 🏓](https://reclub.co/m/ICF5UO) | Selangor / Klang Valley — Puchong | Pickle Wave | Open / All Levels / Unspecified | 2.00 | 25.00 | 12.50 |
| 2026-12-18 (Fri) | 8:00 PM | [👑 3HRS [2.75+] KING COURT CHALLENGE \| LT PRO 48 \| + INTERMEDIATE SOCIAL 🔥P3 Kuchai \| ARRONAX MY](https://reclub.co/m/IF75EL) | KL City — Kuchai Lama | P3 Courts | Low Intermediate (2.5–2.99) | 3.00 | 33.00 | 11.00 |
| 2026-12-18 (Fri) | 8:00 PM | [[MYPC]P3 Kuchai[3HRS] Intermediate Social Fun Game](https://reclub.co/m/JPUMLL) | KL City — Kuchai Lama | P3 Courts | Intermediate (3.0–3.49) | 3.00 | 33.00 | 11.00 |
| 2026-12-18 (Fri) | 8:00 PM | [OFF DUTY Pickleball](https://reclub.co/m/O0A3UF) | Selangor / Klang Valley — Klang | KPM MALL | Open / All Levels / Unspecified | 2.00 | 15.00 | 7.50 |
| 2026-12-18 (Fri) | 8:00 PM | [[6 minutes] 🔥 3.0+ WOMENS DOUBLE 🔥\| 3 hours \| BY mumu](https://reclub.co/m/OK2WTC) | KL City — Kuchai Lama | P3 Courts | Intermediate (3.0–3.49) | 3.00 | 33.00 | 11.00 |
| 2026-12-18 (Fri) | 8:00 PM | [🔥 Intermediate Social Friday Night (indoor)](https://reclub.co/m/QJR341) | Selangor / Klang Valley — Klang | Pickle First Club | Beginner (<2.5) | 2.00 | 20.00 | 10.00 |
| 2026-12-18 (Fri) | 8:00 PM | [BOOM+ PICKLEBALL SOCIAL PLAY Powered by PruBSN](https://reclub.co/m/QQVC2H) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Open / All Levels / Unspecified | 2.00 | 15.00 | 7.50 |
| 2026-12-18 (Fri) | 8:00 PM | [INTERMEDIATE 3hrs [RM25] ATP Social Game on SuperVIP court!](https://reclub.co/m/U7G89N) | Selangor / Klang Valley — Seri Kembangan | Double Bounce Balakong (Dbb) | Low Intermediate (2.5–2.99) | 3.00 | 25.00 | 8.33 |
| 2026-12-18 (Fri) | 8:00 PM | [[FRI-KEPONG ]EARLY BIRD RM 20 WITH T.H.E PICKLE (BEGINNER WELCOMED)](https://reclub.co/m/VMT0V6) | KL City — Kepong | Picklejam Courts, Lotus Kepong | Open / All Levels / Unspecified | 2.00 | 22.00 | 11.00 |
| 2026-12-18 (Fri) | 8:00 PM | [🎊 🎄 PVSC × FRIDAY TAKEOVER (Aura Pro Tour TOUR: The Grand Kickoff) 🎄🎊🎁](https://reclub.co/m/W20DYO) | Selangor / Klang Valley — Kota Damansara | Reserve Pickle & Padel | Open / All Levels / Unspecified | 3.00 | 70.00 | 23.33 |
| 2026-12-18 (Fri) | 8:00 PM | ["FLYDAY” SESSION @ COVERED COURT PLAYA SUBANG by ARRONAX](https://reclub.co/m/YS4XJH) | Selangor / Klang Valley — Petaling Jaya | PLAYA Racquet Club@ Parc Subang | Low Intermediate (2.5–2.99) | 3.00 | 38.00 | 12.67 |
| 2026-12-18 (Fri) | 8:00 PM | [[2.75+] [3 HOURS] Social Competitive Game🔥](https://reclub.co/m/ZHFU0P) | Selangor / Klang Valley — Ampang Selangor | Apex Pickleball | Low Intermediate (2.5–2.99) | 3.00 | 28.00 | 9.33 |
| 2026-12-18 (Fri) | 8:00 PM | [📢[RM18/2H] 6PAX/C - GROUPING INTERMEDIATE🔥SPARRING OPEN PLAY🏆SORRY BEGINNER🚫](https://reclub.co/m/ZSCDAF) | Selangor / Klang Valley — Puchong | Pickle Wave | Low Intermediate (2.5–2.99) | 3.00 | 18.00 | 6.00 |
| 2026-12-18 (Fri) | 8:30 PM | [4HR SPARING LADDER GAME 🪜](https://reclub.co/m/3DND9Q) | Selangor / Klang Valley — Selangor | Athlon Sports Centre @ Broga | Open / All Levels / Unspecified | 4.00 | 18.00 | 4.50 |
| 2026-12-18 (Fri) | 8:30 PM | [🏓🎾PICKY FRIDAY 0️⃣5️⃣9️⃣😍🦾](https://reclub.co/m/78ENIV) | Selangor / Klang Valley — Putrajaya | Jalan Kompleks B | Open / All Levels / Unspecified | 3.00 | 10.00 | 3.33 |
| 2026-12-18 (Fri) | 8:30 PM | [Friendly Match with Prizes](https://reclub.co/m/XE68A0) | Selangor / Klang Valley — Subang Jaya | 91 Pickle Ball Club House | Open / All Levels / Unspecified | 1.50 | — | — |
| 2026-12-18 (Fri) | 8:55 PM | [[King court] Jade + Boomstick ST Demo🔥2.6+ Battle Court GOAT Luck Cup 9th Jan](https://reclub.co/m/0AVGD0) | KL City — Kuchai Lama | Hyprground Courtyard Kuchai Lama | Low Intermediate (2.5–2.99) | 3.00 | 30.00 | 10.00 |
| 2026-12-18 (Fri) | 8:55 PM | [🪇 [3 Hours] Intermediate Game 👑 King Court Challenge 👑 x Franklin Malaysia](https://reclub.co/m/38FFUC) | Selangor / Klang Valley — Subang Jaya | The Pickle Fence | Intermediate (3.0–3.49) | 3.00 | 24.00 | 8.00 |
| 2026-12-18 (Fri) | 8:55 PM | [【3HR RM26】 👑KING COURT CHALLENGE👑 JADE 14/16mm PADDLE TEST 🌴](https://reclub.co/m/7EYAMI) | Selangor / Klang Valley — Petaling Jaya | The Backyard Pickleball | Open / All Levels / Unspecified | 3.00 | 26.00 | 8.67 |
| 2026-12-18 (Fri) | 8:55 PM | [🌴[3Hrs++✌🏻RM31] New Court 91 Hextar 📍 💚Intermediate & Social🏓](https://reclub.co/m/7IE1MI) | Selangor / Klang Valley — Petaling Jaya | 91 Pickleball Clubhouse @ Hextar World | Intermediate (3.0–3.49) | 3.00 | 31.00 | 10.33 |
| 2026-12-18 (Fri) | 8:55 PM | [[4HRS SOCIAL][RM25][LT 48 PRO🎾]](https://reclub.co/m/7XYFOX) | KL City — Dutamas / Solaris | Picklestop | Low Intermediate (2.5–2.99) | 4.00 | 25.00 | 6.25 |
| 2026-12-18 (Fri) | 8:55 PM | [🌴[3Hrs++✌🏻RM32]💚WITH KING COURT👑TOMAZ JOOLA☀️INTERMEDIADE & SOCIAL🏓](https://reclub.co/m/QOIZ27) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Intermediate (3.0–3.49) | 4.00 | 32.00 | 8.00 |
| 2026-12-18 (Fri) | 9:00 PM | [Ladies Night 3 hours Sparring Session](https://reclub.co/m/170PB8) | KL City — Kuala Lumpur | Tropickle Club | Open / All Levels / Unspecified | 3.00 | 30.00 | 10.00 |
| 2026-12-18 (Fri) | 9:00 PM | [[👩🏻‍🦰 LADIES ONLY] NETFLIKR DIVAS DUPR EDITION 🎀🩷](https://reclub.co/m/1LLVXA) | Selangor / Klang Valley — Puchong | Pickledoh @ Uniten | Open / All Levels / Unspecified | 3.00 | 23.00 | 7.67 |
| 2026-12-18 (Fri) | 9:00 PM | [[RM18] ✨DUPR NIGHT✨ MEN'S AND WOMAN'S. OPEN FOR NR TO 3.O LEVEL.](https://reclub.co/m/1UTXWO) | KL City — Kuala Lumpur | Slk Sport Center | Open / All Levels / Unspecified | 2.00 | 18.00 | 9.00 |
| 2026-12-18 (Fri) | 9:00 PM | [💃🕺🏓MIXED 🏓🕺💃](https://reclub.co/m/2NJ9NT) | Selangor / Klang Valley — Puchong | Pickletown | Open / All Levels / Unspecified | 2.00 | 18.00 | 9.00 |
| 2026-12-18 (Fri) | 9:00 PM | [🦠👽 🔵DUPR🔵 ⚔️ [3.5Below] SESSION - Build your rating game 👽🦠](https://reclub.co/m/3BY7Y7) | Selangor / Klang Valley — Seri Kembangan | Pickld | Open / All Levels / Unspecified | 3.00 | 25.00 | 8.33 |
| 2026-12-18 (Fri) | 9:00 PM | [Social/Fun Game £2 hour£](https://reclub.co/m/4BMGZO) | KL City — Sungai Besi | Flex Arena | Open / All Levels / Unspecified | 2.00 | 13.00 | 6.50 |
| 2026-12-18 (Fri) | 9:00 PM | [(2H/RM25)✨ KEPONG PICKLE✨ ALL LEVELS SOCIAL GAMES 🥒 (POWERED by ARRONAX MY) HOST: JASON](https://reclub.co/m/69WNWD) | KL City — Segambut | Pickle Human Rooftop @Segambut | Beginner (<2.5) | 2.00 | 25.00 | 12.50 |
| 2026-12-18 (Fri) | 9:00 PM | [[3-HRS \| RM24] RPC FRIDAY COMPETITIVE LADDER 🚫 NEWBIE @ PICKLD](https://reclub.co/m/7LKOJ5) | Selangor / Klang Valley — Seri Kembangan | Pickld | Low Intermediate (2.5–2.99) | 3.00 | 24.00 | 8.00 |
| 2026-12-18 (Fri) | 9:00 PM | [SUPR FRINITE DINK LADDER](https://reclub.co/m/9AQWUG) | Selangor / Klang Valley — Ampang Selangor | The Challenger Sports Centre (Ampang) | Open / All Levels / Unspecified | 2.00 | 20.00 | 10.00 |
| 2026-12-18 (Fri) | 9:00 PM | [Rally X Christmas social + Christmas gifts](https://reclub.co/m/A4YD4H) | Selangor / Klang Valley — Petaling Jaya | The Backyard Pickleball | Open / All Levels / Unspecified | 3.00 | 33.00 | 11.00 |
| 2026-12-18 (Fri) | 9:00 PM | [🔥 EMPIRE [3HRS INTERMEDIATE] PBSC 🔥 KING’S COURT](https://reclub.co/m/BAFNE3) | Selangor / Klang Valley — Shah Alam | Empire Pickleball (Giant Kemuning Utama) | Intermediate (3.0–3.49) | 2.00 | 28.00 | 14.00 |
| 2026-12-18 (Fri) | 9:00 PM | [Saintz PB Competitive Night game <2 courts> @ BRIO IPC](https://reclub.co/m/DXHA9I) | Selangor / Klang Valley — Mutiara Damansara | Brio Social Club - IPC Shopping Centre Mutiara Damansara | Open / All Levels / Unspecified | 2.50 | 26.00 | 10.40 |
| 2026-12-18 (Fri) | 9:00 PM | [✨ TGIF COMPETITIVE SOCIAL GAME ✨](https://reclub.co/m/EQBE33) | Selangor / Klang Valley — Petaling Jaya | Pickle World @ PJ | Open / All Levels / Unspecified | 2.00 | 18.00 | 9.00 |
| 2026-12-18 (Fri) | 9:00 PM | [🔥🔥[2 hrs] Fun & Friendly Social Game at OPA](https://reclub.co/m/EYJ07E) | Selangor / Klang Valley — Bandar Utama | The Pickleball Academy by OPA | Open / All Levels / Unspecified | 2.00 | 25.00 | 12.50 |
| 2026-12-18 (Fri) | 9:00 PM | [[6 COURTS • 3HR • RM22] FRI-YAY NITE RALLY • FREE NASI LEMAK](https://reclub.co/m/H3SNEW) | Selangor / Klang Valley — Kajang | The Pickleball Place Kajang | Open / All Levels / Unspecified | 3.00 | 22.00 | 7.33 |
| 2026-12-18 (Fri) | 9:00 PM | [Friday Social With Crispy](https://reclub.co/m/HKRCZU) | Selangor / Klang Valley — Selangor | Seven Fit Sports Centre | Open / All Levels / Unspecified | 2.00 | 15.00 | 7.50 |
| 2026-12-18 (Fri) | 9:00 PM | [🔥 3 HRS KING COURT CHALLENGE \| COMPETITIVE GAME](https://reclub.co/m/JQ3GKX) | Selangor / Klang Valley — Petaling Jaya | Hyprground Pickleball S19 | Open / All Levels / Unspecified | 3.00 | 30.00 | 10.00 |
| 2026-12-18 (Fri) | 9:00 PM | [🎄🎁[3Hrs]JINGLE CLASH 2.0 Team Battle with THE LOBSTER🦞@ Cave by PP TOP 3 WiN Prizes 🥇🥈🥉](https://reclub.co/m/JVRD6K) | KL City — Kuala Lumpur | Cave by PP Club | Open / All Levels / Unspecified | 3.00 | 36.00 | 12.00 |
| 2026-12-18 (Fri) | 9:00 PM | [Friday Night Pickle](https://reclub.co/m/KNOU3E) | KL City — Setapak | Connect 22 Racquet Club | Open / All Levels / Unspecified | 2.00 | 23.00 | 11.50 |
| 2026-12-18 (Fri) | 9:00 PM | [Come.welcome to play Kwcmall stadium pickle with Cheras Sport](https://reclub.co/m/LSK2VC) | KL City — Pudu / Imbi | Stadium Pickleball KWC | Intermediate (3.0–3.49) | 2.00 | 20.00 | 10.00 |
| 2026-12-18 (Fri) | 9:00 PM | [Ultras Battle - 5.8 Open gender Cash game](https://reclub.co/m/LYQI4Z) | Selangor / Klang Valley — Bandar Utama | PickleGround One World Hotel, OU | Intermediate (3.0–3.49) | 1.00 | 38.00 | 38.00 |
| 2026-12-18 (Fri) | 9:00 PM | [RM16🔥[2H] MENS: FRIDAY SOCIAL GAME WITH THE DINK BROS🏓](https://reclub.co/m/OCPDFQ) | KL City — Setapak | Pickle Valley @ Setapak | Open / All Levels / Unspecified | 2.00 | 16.00 | 8.00 |
| 2026-12-18 (Fri) | 9:00 PM | [LADIES NIGHT SOCIAL LADDER -[WEEKDAYS CREW x FRANKLIN]](https://reclub.co/m/PVF72A) | Selangor / Klang Valley — Cyberjaya | SEJIWA Social Club Pickleball | Open / All Levels / Unspecified | 3.00 | 28.00 | 9.33 |
| 2026-12-18 (Fri) | 9:00 PM | [⏰3HRS \| FIXED PARTNER NIGHT \| TOURNEY PREP 🥇\| 3 COURT \| COMPETETIVE BATTLE ⚒️](https://reclub.co/m/QBMBOF) | Selangor / Klang Valley — Puchong | Pickledoh @ Uniten | Open / All Levels / Unspecified | 3.00 | 20.00 | 6.67 |
| 2026-12-18 (Fri) | 9:00 PM | [[3.0] 🔥 3HR COMPETITIVE SOCIAL PLAY 🔥 PIU PIU FRIYAY 🔥 Powered by Franklin MY](https://reclub.co/m/R97T52) | Selangor / Klang Valley — Petaling Jaya | PJ Collective | Open / All Levels / Unspecified | 2.00 | 36.00 | 18.00 |
| 2026-12-18 (Fri) | 9:00 PM | [RM16🔥 [2H] LADIES: FRIDAY SOCIAL GAME WITH PICKLE LADIES🏓](https://reclub.co/m/SZZDUA) | KL City — Setapak | Pickle Valley @ Setapak | Open / All Levels / Unspecified | 2.00 | 16.00 | 8.00 |
| 2026-12-18 (Fri) | 9:00 PM | [FIXED PARTNER LADDER🪜[3HRS]RM32 EARLY BIRD \| THE HOOD \| LIFETIME LT48 PRO🏓✨](https://reclub.co/m/U8S19W) | KL City — Chow Kit | The Hood | Open / All Levels / Unspecified | 3.00 | 32.00 | 10.67 |
| 2026-12-18 (Fri) | 9:00 PM | [{RM25} 🏆3HRS DOUBLE INTENSE GAME FOR INTERMEDIATE🏆 POWERED BY FRANKLIN MY🎾](https://reclub.co/m/X0O1ZO) | Selangor / Klang Valley — Subang Jaya | Grand Pickleball Arena (GPA) | Intermediate (3.0–3.49) | 3.00 | 25.00 | 8.33 |
| 2026-12-18 (Fri) | 9:00 PM | [2HRS 🚩 FRIDAY LET'S PLAY \| SOCIAL GAME](https://reclub.co/m/XRH6IP) | Selangor / Klang Valley — Klang | Pickle First Club | Open / All Levels / Unspecified | 2.00 | 18.00 | 9.00 |
| 2026-12-18 (Fri) | 9:55 PM | [[3hrs/RM18]CHDL x DEPC🔥🔥Friday Night Shift🔥🔥](https://reclub.co/m/CXWKRV) | Selangor / Klang Valley — Subang Jaya | The Lakeview Club | Open / All Levels / Unspecified | 3.00 | 18.00 | 6.00 |
| 2026-12-18 (Fri) | 10:00 PM | [🏐ITO MOVEMENT \| FRIDAY SOCIAL](https://reclub.co/m/AGILKH) | Selangor / Klang Valley — Puchong | Pickle Wave | Open / All Levels / Unspecified | 2.00 | 20.00 | 10.00 |
| 2026-12-18 (Fri) | 10:00 PM | [Pickleball Social](https://reclub.co/m/HBOLEH) | Selangor / Klang Valley — Selangor | Seven Fit Sports Centre | Open / All Levels / Unspecified | 2.00 | — | — |
| 2026-12-18 (Fri) | 10:00 PM | [PREMEO MIXED DOUBLE LADDER (FIXED PAIRS)](https://reclub.co/m/LCG7S1) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Open / All Levels / Unspecified | 3.00 | 33.00 | 11.00 |
| 2026-12-18 (Fri) | 10:00 PM | [[3hrs] Friday Night Sweat out 💃🏻](https://reclub.co/m/QZPJZU) | Selangor / Klang Valley — Puchong | Pickle Wave | Intermediate (3.0–3.49) | 3.00 | 22.00 | 7.33 |
| 2026-12-18 (Fri) | 10:00 PM | [[3Hrs✌🏻RM20 ]🔥 FRIDAY NIGHT SPARRING \| DEPC X Picklepan @LAKEVIEW SUBANG](https://reclub.co/m/TMZ0T9) | Selangor / Klang Valley — Subang Jaya | The Lakeview Club | Open / All Levels / Unspecified | 3.00 | 20.00 | 6.67 |
| 2026-12-18 (Fri) | 11:00 PM | [PBP Friday I’m In Love 2H Ladder🪜 Session @ GPA Subang *Powered by OBS*](https://reclub.co/m/P2ODAS) | Selangor / Klang Valley — Subang Jaya | Grand Pickleball Arena (GPA) | Open / All Levels / Unspecified | 2.00 | 18.00 | 9.00 |
| 2026-12-19 (Sat) | 6:55 AM | [🌞BEGINNER PICKLEBALL COACHING \| CERTIFIED COACH](https://reclub.co/m/07AX12) | KL City — Bukit Jalil | Pickle Pop Club @ Bukit Jalil | Beginner (<2.5) | 1.00 | — | — |
| 2026-12-19 (Sat) | 6:55 AM | [🐛 Early worms 19/12 @ DINK 2 WINNER STAY@ VIP Court](https://reclub.co/m/DH9E6W) | Selangor / Klang Valley — Petaling Jaya | DINK2 Pickleball courts | Open / All Levels / Unspecified | 2.00 | 12.00 | 6.00 |
| 2026-12-19 (Sat) | 6:55 AM | [Pickleball Social with Reeve](https://reclub.co/m/IIRS5Y) | KL City — Cheras KL | Alpha Genz Club ( Pickleball Sports Centre ) | Open / All Levels / Unspecified | 2.00 | 6.00 | 3.00 |
| 2026-12-19 (Sat) | 7:00 AM | [【FOCUS DRILLS-Baseline to Kitchen】until Master v Coach Jack](https://reclub.co/m/CM9ZKE) | KL City — Kuchai Lama | P3 Courts | Low Intermediate (2.5–2.99) | 2.00 | 55.00 | 27.50 |
| 2026-12-19 (Sat) | 7:00 AM | [[19/12][Pickle Paddle Pop][7am-9am]🥒Social Game x 👽Alien Pickleball House🥒](https://reclub.co/m/D3MN02) | Selangor / Klang Valley — Seri Kembangan | Pickle Padel Pop | Beginner (<2.5) | 2.00 | 18.00 | 9.00 |
| 2026-12-19 (Sat) | 7:00 AM | [⛳️ Coaching with JT (1 on 1) Lake View Court E ⛳️](https://reclub.co/m/KP4TS2) | Selangor / Klang Valley — Subang Jaya | The Lakeview Club | Open / All Levels / Unspecified | 1.00 | — | — |
| 2026-12-19 (Sat) | 7:00 AM | [Saturday Morning DUPR + 3Hrs Competitive Games](https://reclub.co/m/OUIVPX) | Selangor / Klang Valley — Seri Kembangan | Pickle Valley 2 , Balakong | Low Intermediate (2.5–2.99) | 5.00 | 20.00 | 4.00 |
| 2026-12-19 (Sat) | 7:00 AM | [RM10 - 5Hrs Saturday Morning Competitive & Casual Games](https://reclub.co/m/P85V1M) | Selangor / Klang Valley — Seri Kembangan | Pickle Valley 2 , Balakong | Open / All Levels / Unspecified | 5.00 | 10.00 | 2.00 |
| 2026-12-19 (Sat) | 7:00 AM | [SAT 7AM ,BALL MACHINE DRILLING SESSION @ Pickle Vibe Kepong](https://reclub.co/m/ULAJL2) | KL City — Kepong | The Pickle Vibe @ Kepong | Open / All Levels / Unspecified | 2.00 | 65.00 | 32.50 |
| 2026-12-19 (Sat) | 7:55 AM | [🌞👑[RM12/15/19] EARLY BIRD RM10/13/17 - 2/3/4 HRS 🏆 WINNER STAY 🔥💦](https://reclub.co/m/KZ4KAK) | KL City — Bukit Jalil | Pickle Pop Club @ Bukit Jalil | Open / All Levels / Unspecified | 4.00 | 19.00 | 4.75 |
| 2026-12-19 (Sat) | 8:00 AM | [🏓 3 HRS RM10 HAPPY SOCIAL GAME 🏓](https://reclub.co/m/MOFGJE) | Selangor / Klang Valley — Petaling Jaya | The Backyard Pickleball | Open / All Levels / Unspecified | 3.00 | 10.00 | 3.33 |
| 2026-12-19 (Sat) | 8:00 AM | [Top💖[Franklin Ball]Saturday Social With Dreamtop🥒🥒](https://reclub.co/m/PHRKKC) | Selangor / Klang Valley — Klang | KSP (KS Picklepoint) | Low Intermediate (2.5–2.99) | 2.00 | 22.00 | 11.00 |
| 2026-12-19 (Sat) | 8:00 AM | [🏓 3 HRS RM10 HAPPY SOCIAL GAME 🏓](https://reclub.co/m/QB3JHX) | Selangor / Klang Valley — Petaling Jaya | Dink! Pickle Daily | Open / All Levels / Unspecified | 3.00 | 10.00 | 3.33 |
| 2026-12-19 (Sat) | 8:00 AM | [[RM10] 2 Hrs Kinrara/Puchong Pickleball Social with PKV](https://reclub.co/m/QS8UBK) | Selangor / Klang Valley — Puchong | Pickle Wave | Low Intermediate (2.5–2.99) | 2.00 | 10.00 | 5.00 |
| 2026-12-19 (Sat) | 8:00 AM | [Sat Morning Peeps Pickle Sweat 2Hr Pro court @ The hood](https://reclub.co/m/ZXW0FV) | KL City — Chow Kit | The Hood | Open / All Levels / Unspecified | 2.00 | 28.00 | 14.00 |
| 2026-12-19 (Sat) | 8:55 AM | [🌞👑[RM12/15] EARLY BIRD RM10/13 - 2/3 HRS 🏆 WINNER STAY 🔥💦](https://reclub.co/m/21AUSF) | KL City — Bukit Jalil | Pickle Pop Club @ Bukit Jalil | Open / All Levels / Unspecified | 3.00 | 15.00 | 5.00 |
| 2026-12-19 (Sat) | 9:00 AM | [FRiDAy DeMo MPP/EPP \| COUNTER&ATTACK:DOUBLE BACKHAND TRANSITION TO THE KITCHEN\|MASTERCLASS🎾× FRIDAY](https://reclub.co/m/9BDICZ) | Selangor / Klang Valley — USJ | Sky Park @ One City Usj | Open / All Levels / Unspecified | 2.00 | 160.00 | 80.00 |
| 2026-12-19 (Sat) | 9:00 AM | [☀️ [2hrs] Sat Selkirk Demo Day + Drills & Skills \| 2.3 & Above](https://reclub.co/m/FYW3PY) | KL City — Pudu / Imbi | Stadium Pickleball KWC | Beginner (<2.5) | 2.00 | 20.00 | 10.00 |
| 2026-12-19 (Sat) | 9:00 AM | [💦 Saturday Morning Sweat 💦 2Courts \| 3 Hours \| Powered by SKL ⚡️](https://reclub.co/m/JGXHLS) | Selangor / Klang Valley — Puchong | Bounce Pickleball @Okr | Open / All Levels / Unspecified | 3.00 | 25.00 | 8.33 |
| 2026-12-19 (Sat) | 9:00 AM | [RM12 for 3 HOURS💥 Pickle Nation Open Play 💥](https://reclub.co/m/KUFEGF) | Selangor / Klang Valley — Shah Alam | Pickle Nation Malaysia | Open / All Levels / Unspecified | 3.00 | 12.00 | 4.00 |
| 2026-12-19 (Sat) | 9:00 AM | [(RM 15❗️) 3HR 9-12pm❄️ SATURDAY MORNINGGG SOCIAL FUN PLAY🥒 @Hyprground Sg Buloh](https://reclub.co/m/N2R0Y9) | Selangor / Klang Valley — Shah Alam | Hyprground Sungai Buloh | Low Intermediate (2.5–2.99) | 3.00 | 15.00 | 5.00 |
| 2026-12-19 (Sat) | 9:00 AM | [KL \| RM15 💸 3HR 🏓 SOCIAL @ Hyprground Kuchai Lama](https://reclub.co/m/URY07G) | KL City — Kuchai Lama | Hyprground Courtyard Kuchai Lama | Low Intermediate (2.5–2.99) | 3.00 | 15.00 | 5.00 |
| 2026-12-19 (Sat) | 9:00 AM | [SKYCOURTS PICKLEBALL FUN TOURNAMENT FOR WOMAN BEGINNER MAXIMUM 8 PAIRS](https://reclub.co/m/VGXLAU) | KL City — KLCC | SkyCourt KLCC | Beginner (<2.5) | 4.00 | 100.00 | 25.00 |
| 2026-12-19 (Sat) | 9:00 AM | [【BEGINNER-FRIENDLY】Guided Drilling Session + Guided Play 🏓](https://reclub.co/m/WLJ1VA) | Selangor / Klang Valley — Ampang Selangor | Apex Pickleball | Beginner (<2.5) | 2.00 | 35.00 | 17.50 |
| 2026-12-19 (Sat) | 9:00 AM | [‼️Pickle Yoga Inner Energy Transmission Private Coaching Session ‼️power by KK NG](https://reclub.co/m/X7XCPS) | Selangor / Klang Valley — Ampang Selangor | Apex Pickleball | Low Intermediate (2.5–2.99) | 2.00 | 500.00 | 250.00 |
| 2026-12-19 (Sat) | 9:00 AM | [‼️RM 18.88 FOR 4 HOURS 4 HOURS 4 HOURS ‼️ upper beginner - intermediate GAMES](https://reclub.co/m/ZQ6S8T) | Selangor / Klang Valley — Ampang Selangor | Apex Pickleball | Beginner (<2.5) | 4.00 | 18.88 | 4.72 |
| 2026-12-19 (Sat) | 9:55 AM | [🌞👑[RM12] EARLY BIRD RM10 - 2 HRS 🏆 WINNER STAY 🔥💦](https://reclub.co/m/295DX5) | KL City — Bukit Jalil | Pickle Pop Club @ Bukit Jalil | Open / All Levels / Unspecified | 2.00 | 12.00 | 6.00 |
| 2026-12-19 (Sat) | 9:55 AM | [🔥LIMITED TIME PROMO RM13‼️AIRCON INDOOR PLAY WITH COMFY SATURDAY MORNING SOCIAL. ALL WELCOME!](https://reclub.co/m/TY5T0M) | KL City — Cheras KL | Alpha Genz Club ( Pickleball Sports Centre ) | Open / All Levels / Unspecified | 3.00 | 13.00 | 4.33 |
| 2026-12-19 (Sat) | 10:00 AM | [👑 Champion Courts - Winner Stays And Social, Play, Win, Stay, Repeat ‼️](https://reclub.co/m/92AR4C) | KL City — Dutamas / Solaris | Picklestop | Open / All Levels / Unspecified | 4.00 | 18.00 | 4.50 |
| 2026-12-19 (Sat) | 10:00 AM | [RM15 2hours Morning Rally Session x Ultra Sports Center](https://reclub.co/m/A5WS1W) | Selangor / Klang Valley — Selayang | Ultra Sports Center - 168 Park Mall Selayang | Open / All Levels / Unspecified | 2.00 | 15.00 | 7.50 |
| 2026-12-19 (Sat) | 10:00 AM | [🔥 RM20 🔥 beginners to intermediate social games 🔥](https://reclub.co/m/CDE6YH) | Selangor / Klang Valley — Ara Damansara | NZX Sports Arena | Low Intermediate (2.5–2.99) | 2.00 | 20.00 | 10.00 |
| 2026-12-19 (Sat) | 10:00 AM | [🙂3-Hrs Social Social Game 🏓 First Shot (Sat 10am-1pm) ♥️ All Levels 🙂 Happy Dinkers 🙂](https://reclub.co/m/ESYNB3) | Selangor / Klang Valley — Petaling Jaya | First Shot Pickleball | Open / All Levels / Unspecified | 3.00 | 35.00 | 11.67 |
| 2026-12-19 (Sat) | 10:00 AM | [🏓 19/12 Drill & Apply W1 - Setup & Dinking, 10am-12noon](https://reclub.co/m/J99SJ8) | KL City — TTDI | Pickle Grove | Low Intermediate (2.5–2.99) | 2.00 | 140.00 | 70.00 |
| 2026-12-19 (Sat) | 10:00 AM | [[SAT- Beginner Social] Early Bird RM 13 with T.H.E Pickle (Free Drinks)](https://reclub.co/m/K923I7) | KL City — Kuala Lumpur | Slk Sport Center | Open / All Levels / Unspecified | 2.00 | 15.00 | 7.50 |
| 2026-12-19 (Sat) | 10:00 AM | [3HRS Social Pickle w/ Pickle No-Cap! Club #104.3 [The Lakeview Club][Subang Jaya]](https://reclub.co/m/RFKK8J) | Selangor / Klang Valley — Subang Jaya | The Lakeview Club | Open / All Levels / Unspecified | 3.00 | 15.00 | 5.00 |
| 2026-12-19 (Sat) | 10:00 AM | [🏆002 COMPETITIVE GAME 📍THE PICKLE HUB ⏰SAT 10:00AM](https://reclub.co/m/W3619V) | Selangor / Klang Valley — Cheras Selangor | The Pickle Hub | Open / All Levels / Unspecified | 3.00 | 18.00 | 6.00 |
| 2026-12-19 (Sat) | 10:00 AM | [[RM10] 2 Hrs Kinrara/Puchong Pickleball Social with PKV](https://reclub.co/m/YENSFJ) | Selangor / Klang Valley — Puchong | Pickle Wave | Low Intermediate (2.5–2.99) | 2.00 | 10.00 | 5.00 |
| 2026-12-19 (Sat) | 10:00 AM | [RM15 (3H) Winner stay Pickleball King & Queen court & Social courts@ Balakong](https://reclub.co/m/YMMLDP) | Selangor / Klang Valley — Seri Kembangan | Pickld | Open / All Levels / Unspecified | 3.00 | 15.00 | 5.00 |
| 2026-12-19 (Sat) | 11:00 AM | [⚡[2hrs] Sat Intense Social @ Tournament Courts 🔥 \| Adv Beginner-Advance Players](https://reclub.co/m/F4B3JR) | KL City — Pudu / Imbi | Stadium Pickleball KWC | Low Intermediate (2.5–2.99) | 2.00 | 15.00 | 7.50 |
| 2026-12-19 (Sat) | 11:00 AM | [🙂DUPR Game ⭐ First Shot (Saturday 11am) ❤️ All Levels 🙂 Happy Dinkers 🙂](https://reclub.co/m/NXLYFW) | Selangor / Klang Valley — Petaling Jaya | First Shot Pickleball | Open / All Levels / Unspecified | 2.00 | 29.00 | 14.50 |
| 2026-12-19 (Sat) | 11:00 AM | [👗👗 Lady Private with Coach Vicki](https://reclub.co/m/UH556L) | Selangor / Klang Valley — Tropicana | Ancubic pickle club | Beginner (<2.5) | 1.00 | 100.00 | 100.00 |
| 2026-12-19 (Sat) | 12:00 PM | [‼️ Intermediate Private Coaching Session ‼️power by Apex](https://reclub.co/m/8F3ETI) | Selangor / Klang Valley — Ampang Selangor | Apex Pickleball | Low Intermediate (2.5–2.99) | 1.00 | 150.00 | 150.00 |
| 2026-12-19 (Sat) | 12:00 PM | [SAT 12PM BALL MACHINE DRILLING SESSION @ Pickle Vibe Kepong](https://reclub.co/m/S2DWA2) | KL City — Kepong | The Pickle Vibe @ Kepong | Open / All Levels / Unspecified | 2.00 | 65.00 | 32.50 |
| 2026-12-19 (Sat) | 12:00 PM | [👶👧👦 Junior Group Lesson wt Coach Vicki](https://reclub.co/m/WHXFZZ) | Selangor / Klang Valley — Tropicana | Ancubic pickle club | Beginner (<2.5) | 1.00 | 45.00 | 45.00 |
| 2026-12-19 (Sat) | 12:55 PM | [【3HR🔥RM20】 DEMO RPM JADE TESTING🌴TGIS SOCIAL FUN DAY🌴](https://reclub.co/m/NUM145) | Selangor / Klang Valley — Petaling Jaya | The Backyard Pickleball | Open / All Levels / Unspecified | 3.00 | 20.00 | 6.67 |
| 2026-12-19 (Sat) | 12:55 PM | [🔥DUPR NR friendly RM18/3Hr . Split by Level and Handicap for ladies](https://reclub.co/m/YD2IBS) | KL City — Cheras KL | Alpha Genz Club ( Pickleball Sports Centre ) | Open / All Levels / Unspecified | 3.00 | 18.00 | 6.00 |
| 2026-12-19 (Sat) | 1:00 PM | [🥤Bloop Soda DUPR Doubles [RM25 DUPR Ladder Doubles]](https://reclub.co/m/0QN0OX) | Selangor / Klang Valley — Petaling Jaya | PJ Collective | Beginner (<2.5) | 2.00 | 25.00 | 12.50 |
| 2026-12-19 (Sat) | 1:00 PM | [KL \| RM12 🔥INTENSE SOCIAL PLAY 🔥 @ Hyprground Kuchai Lama](https://reclub.co/m/8JBOWS) | KL City — Kuchai Lama | Hyprground Courtyard Kuchai Lama | Low Intermediate (2.5–2.99) | 3.00 | 12.00 | 4.00 |
| 2026-12-19 (Sat) | 1:00 PM | [🍉 🎾 😁 3HRS • 5 COURTS • SMASH MY PICKLE FUN SOCIAL](https://reclub.co/m/9VBIU1) | KL City — Kuala Lumpur | Pickle Grove | Open / All Levels / Unspecified | 3.00 | 38.00 | 12.67 |
| 2026-12-19 (Sat) | 1:00 PM | [2.75+ 3HR 7pax PJ Intermediate game](https://reclub.co/m/F17K4A) | Selangor / Klang Valley — Petaling Jaya | Hyprground Pickleball S19 | Low Intermediate (2.5–2.99) | 3.00 | 33.00 | 11.00 |
| 2026-12-19 (Sat) | 1:00 PM | [(RM 15❗️) 3HR 1-4Pm❄️ SATURDAY AFTERNOON SOCIAL FUN PLAY🔥 @Hyprground Sg Buloh](https://reclub.co/m/QSKOTI) | Selangor / Klang Valley — Shah Alam | Hyprground Sungai Buloh | Low Intermediate (2.5–2.99) | 3.00 | 15.00 | 5.00 |
| 2026-12-19 (Sat) | 1:00 PM | [‼️ Upper Intermediate LT 48 Private Coaching Session ‼️power by Apex](https://reclub.co/m/U8XRH3) | Selangor / Klang Valley — Ampang Selangor | Apex Pickleball | Low Intermediate (2.5–2.99) | 2.00 | 400.00 | 200.00 |
| 2026-12-19 (Sat) | 2:00 PM | [[RM30][LADDER][COMPETITIVE]Climb the leaderboard!](https://reclub.co/m/2QKKBU) | KL City — Damansara Heights | The Pxp Pickleball Club | Open / All Levels / Unspecified | 3.00 | 30.00 | 10.00 |
| 2026-12-19 (Sat) | 2:00 PM | [The Coconut Group - 3Hrs 3.0+ Competitive Play](https://reclub.co/m/ALJDVR) | Selangor / Klang Valley — Petaling Jaya | The Kitch’n Club | Intermediate (3.0–3.49) | 3.00 | 35.00 | 11.67 |
| 2026-12-19 (Sat) | 2:00 PM | [Xmas Potluck PB party](https://reclub.co/m/IHSAE1) | KL City — Kepong | Picklejam Courts, Lotus Kepong | Open / All Levels / Unspecified | 3.00 | 25.00 | 8.33 |
| 2026-12-19 (Sat) | 2:00 PM | [RM 22 🦄 3 Hours Game @ Training Courts Tomaz Subang!](https://reclub.co/m/IUCQGS) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Open / All Levels / Unspecified | 3.00 | 22.00 | 7.33 |
| 2026-12-19 (Sat) | 2:00 PM | [RM12 for 3 HOURS💥 Pickle Nation Open Play 💥](https://reclub.co/m/JKLDFO) | Selangor / Klang Valley — Shah Alam | Pickle Nation Malaysia | Open / All Levels / Unspecified | 3.00 | 12.00 | 4.00 |
| 2026-12-19 (Sat) | 3:00 PM | [🎾✨ WEEKLY KIDS PLAY DAY ✨🎾](https://reclub.co/m/5NDWYI) | Selangor / Klang Valley — Shah Alam | Pickle Nation Malaysia | Open / All Levels / Unspecified | 2.00 | — | — |
| 2026-12-19 (Sat) | 3:00 PM | [[RM25 \| 3HRS] FIXED PARTNER LADDER🪜THE HOOD \| LIFETIME LT48 PRO🏓✨](https://reclub.co/m/A877YE) | KL City — Chow Kit | The Hood | Open / All Levels / Unspecified | 3.00 | 25.00 | 8.33 |
| 2026-12-19 (Sat) | 3:00 PM | [‼️ Intermediate Private Coaching Session ‼️power by Apex](https://reclub.co/m/OFPINV) | Selangor / Klang Valley — Ampang Selangor | Apex Pickleball | Low Intermediate (2.5–2.99) | 1.00 | 120.00 | 120.00 |
| 2026-12-19 (Sat) | 3:00 PM | [3 HOUR[RM 18] 🩵FREE PADDLE+CHALLENGE COURT 🎾 PICKLE SOCIETY POWERED BY TOYOTA QUAYSIDE & FRIDAY 🔥](https://reclub.co/m/TWKCWS) | Selangor / Klang Valley — USJ | Sky Park @ One City Usj | Open / All Levels / Unspecified | 3.00 | 18.00 | 6.00 |
| 2026-12-19 (Sat) | 3:00 PM | [[3HRS] Free🥤 Intermediate Game @ Double Bounce, Balakong](https://reclub.co/m/Z8S3V8) | Selangor / Klang Valley — Seri Kembangan | Double Bounce Balakong (Dbb) | Low Intermediate (2.5–2.99) | 3.00 | 22.00 | 7.33 |
| 2026-12-19 (Sat) | 4:00 PM | [👑LADIES WEEKEND SOCIAL GAME SATURDATE📍THE HOOD](https://reclub.co/m/5IGHFL) | KL City — Chow Kit | The Hood | Open / All Levels / Unspecified | 2.00 | 20.00 | 10.00 |
| 2026-12-19 (Sat) | 4:00 PM | [‼️ Intermediate Private Coaching Session ‼️power by Apex](https://reclub.co/m/606APW) | Selangor / Klang Valley — Ampang Selangor | Apex Pickleball | Low Intermediate (2.5–2.99) | 1.00 | 180.00 | 180.00 |
| 2026-12-19 (Sat) | 4:00 PM | [ANNIVERSARY EVENT - YES (YEAR END SESSION) 🎉 BP X CD X PR](https://reclub.co/m/95539L) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Open / All Levels / Unspecified | 3.00 | 38.00 | 12.67 |
| 2026-12-19 (Sat) | 4:00 PM | [3.0+ COMPETITIVE GAMES🔥LT BALL🥎(1 KING COURT) 👑](https://reclub.co/m/BMAMM2) | KL City — Segambut | Pickle Human Rooftop @Segambut | Intermediate (3.0–3.49) | 2.50 | 20.00 | 8.00 |
| 2026-12-19 (Sat) | 4:00 PM | [<🎫 RM35> Weekend Drilling Session⚔️ Level UP Training together⚡️ @New Court Hyprground SgBuloh✨](https://reclub.co/m/HJ2Q4F) | Selangor / Klang Valley — Shah Alam | Hyprground Sungai Buloh | Low Intermediate (2.5–2.99) | 2.00 | 35.00 | 17.50 |
| 2026-12-19 (Sat) | 4:00 PM | [[3 hours] Serve, Siam, Siao & Potluck together Before 2027](https://reclub.co/m/YY5T9L) | Selangor / Klang Valley — Petaling Jaya | Dink! Pickle Daily | Open / All Levels / Unspecified | 3.00 | 36.00 | 12.00 |
| 2026-12-19 (Sat) | 4:55 PM | [INT OP • 002 • 3HRS LT Balls](https://reclub.co/m/XADL95) | KL City — Kuchai Lama | P3 Courts | Open / All Levels / Unspecified | 3.00 | — | — |
| 2026-12-19 (Sat) | 5:00 PM | [MAD Saturday Social](https://reclub.co/m/5RE3EG) | KL City — Bukit Kiara | Pickle Social Club | Low Intermediate (2.5–2.99) | 2.00 | 25.00 | 12.50 |
| 2026-12-19 (Sat) | 5:00 PM | [3Hr ‼️ [Rm20] Tomaz intermediate Sparring Open Play](https://reclub.co/m/903OT8) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Open / All Levels / Unspecified | 3.00 | 20.00 | 6.67 |
| 2026-12-19 (Sat) | 5:00 PM | [🎄 Dink, Drink & Be Merry! 🥂 \| Xmas Pickleball Party 🎅🏻](https://reclub.co/m/GB46AQ) | Selangor / Klang Valley — Petaling Jaya | PLAYA Racquet Club @ Hextar World | Open / All Levels / Unspecified | 3.00 | 59.00 | 19.67 |
| 2026-12-19 (Sat) | 5:00 PM | [👶👧👦 Junior Group Lesson wt Coach Vicki](https://reclub.co/m/XZQ2ZR) | Selangor / Klang Valley — Tropicana | Ancubic pickle club | Beginner (<2.5) | 2.00 | 45.00 | 22.50 |
| 2026-12-19 (Sat) | 6:00 PM | [👗👗 Lady Private with Coach Vicki](https://reclub.co/m/75I691) | Selangor / Klang Valley — Tropicana | Ancubic pickle club | Beginner (<2.5) | 1.00 | 100.00 | 100.00 |
| 2026-12-19 (Sat) | 6:00 PM | [KL \| RM18 💸 3HR 🏓 SOCIAL PLAY @ Hyprground Kuchai Lama](https://reclub.co/m/J37LJH) | KL City — Kuchai Lama | Hyprground Courtyard Kuchai Lama | Low Intermediate (2.5–2.99) | 3.00 | 18.00 | 6.00 |
| 2026-12-19 (Sat) | 6:00 PM | [(RM9) Open play @ PICKLE POINT PJ](https://reclub.co/m/UFZZEP) | Selangor / Klang Valley — Petaling Jaya | Pickle Point | Low Intermediate (2.5–2.99) | 2.00 | 9.00 | 4.50 |
| 2026-12-19 (Sat) | 7:00 PM | [🎄 PTB XMAS GATHERING 2026! 🎅🏓](https://reclub.co/m/8V8CT1) | KL City — Pudu / Imbi | Pickleyard @ On Court | Open / All Levels / Unspecified | 4.00 | 65.00 | 16.25 |
| 2026-12-19 (Sat) | 7:00 PM | [🌺 Ladies Free Sat Board Game Social Session 🎲 Beginners are welcome~](https://reclub.co/m/JYC27R) | KL City — Kepong | Beutea 茶仙子 @ Kepong | Open / All Levels / Unspecified | 3.50 | 10.00 | 2.86 |
| 2026-12-19 (Sat) | 7:00 PM | [🦌🎄 PicklePop Christmas Soirée ☃️🎅🏻 【 Dress code： Red or Green or White 🧑🏻‍🎄❄️】](https://reclub.co/m/UEJ40O) | Selangor / Klang Valley — Klang | Pickleball Valley | Open / All Levels / Unspecified | 3.00 | 50.00 | 16.67 |
| 2026-12-19 (Sat) | 7:00 PM | [Weekend Social is Here Everyone..All Level Are Welcome To Join Ya..See You Guys There..✌️](https://reclub.co/m/XDN9ZT) | KL City — Cheras KL | Alpha Genz Club ( Pickleball Sports Centre ) | Open / All Levels / Unspecified | 4.00 | 20.00 | 5.00 |
| 2026-12-19 (Sat) | 7:00 PM | [🔥HUAT⚡️[RM15] Puchong@Social Beginner Friendly](https://reclub.co/m/ZUUVT6) | Selangor / Klang Valley — Puchong | KSL Puchong | Beginner (<2.5) | 2.00 | 15.00 | 7.50 |
| 2026-12-19 (Sat) | 7:50 PM | [🎄 NIGHTKIDS CHRISTMAS MEGA PARTY 2026 🔥 \| FREE CHAGEE 🧋+ RM2,600++ LUCKY DRAW PRIZE 🎅🏼🧑‍🎄🎁🎉](https://reclub.co/m/BAGK65) | Selangor / Klang Valley — Cheras Selangor | The Pickle Hub | Open / All Levels / Unspecified | 4.00 | 49.00 | 12.25 |
| 2026-12-19 (Sat) | 7:55 PM | [4hrs 💥Rm29💥Competitive Session @ Starling Pickl3 Town](https://reclub.co/m/2C0XS8) | Selangor / Klang Valley — Damansara Utama | Starling Pickl3 Town | Low Intermediate (2.5–2.99) | 4.00 | 29.00 | 7.25 |
| 2026-12-19 (Sat) | 7:55 PM | [【4HR🔥RM28】KING COURT CHALLENGE 👑RPM JADE PADDLE TEST💥SOCIAL NIGHT🌴](https://reclub.co/m/95C90F) | Selangor / Klang Valley — Petaling Jaya | The Backyard Pickleball | Open / All Levels / Unspecified | 4.00 | 28.00 | 7.00 |
| 2026-12-19 (Sat) | 7:55 PM | [3H🔥6Pax King Court Winner Stay Unlimited (RM18) 2.5+ Social Game GOAT Luck Cup](https://reclub.co/m/Z0WR3X) | Selangor / Klang Valley — Cheras Selangor | The Pickle Hub | Low Intermediate (2.5–2.99) | 3.00 | 18.00 | 6.00 |
| 2026-12-19 (Sat) | 8:00 PM | [UYL Saturday Social Game](https://reclub.co/m/248HOO) | Selangor / Klang Valley — Selangor | 422 | Open / All Levels / Unspecified | 2.00 | 10.00 | 5.00 |
| 2026-12-19 (Sat) | 8:00 PM | [TMTP SOCIETIES 365 DAYS - BEFORE THE FIRST SERVE 🎊](https://reclub.co/m/64Q13K) | Selangor / Klang Valley — Ampang Selangor | Apex Pickleball | Low Intermediate (2.5–2.99) | 5.00 | 35.00 | 7.00 |
| 2026-12-19 (Sat) | 8:00 PM | [[3 HOURS] [RM25] @ Urban Pickle x Picklechu Inc. 🪜 Saturday Social Ladder! 🔥](https://reclub.co/m/AFZCOZ) | KL City — Kuala Lumpur | Urban Pickle | Open / All Levels / Unspecified | 3.00 | 25.00 | 8.33 |
| 2026-12-19 (Sat) | 8:00 PM | [[2.8++] [LT 🎾] PRE XMAS SATURDAY PVSC COMP SESH 🔗](https://reclub.co/m/BEM2ZG) | Selangor / Klang Valley — Petaling Jaya | Hyprground Pickleball S19 | Low Intermediate (2.5–2.99) | 3.00 | 35.00 | 11.67 |
| 2026-12-19 (Sat) | 8:00 PM | [(CHALLENGE + SOCIAL GAME) KING/ QUEEN OF THE COURT](https://reclub.co/m/D24HXB) | KL City — Dutamas / Solaris | Picklestop | Open / All Levels / Unspecified | 3.50 | 23.00 | 6.57 |
| 2026-12-19 (Sat) | 8:00 PM | [FREE \| CYBERSOUTH SOCIAL PLAY \| 3 Hours \| 8PM-11PM](https://reclub.co/m/DC42NM) | Selangor / Klang Valley — Selangor | Casawood Outdoor Badminton Court | Open / All Levels / Unspecified | 3.00 | — | — |
| 2026-12-19 (Sat) | 8:00 PM | [‼️[3HR RM22] ‼️SUPER SATURDAY ALL LEVEL NIGHT GAME‼️with HOST JASON @Bukit Jalil](https://reclub.co/m/DWSVWL) | KL City — Bukit Jalil | Pickle Pop Club @ Bukit Jalil | Open / All Levels / Unspecified | 3.00 | 22.00 | 7.33 |
| 2026-12-19 (Sat) | 8:00 PM | [4HRS! [RM29] King Court 👑 Intermediate/Social Game 🍨](https://reclub.co/m/E0GA5C) | Selangor / Klang Valley — Mutiara Damansara | Brio Social Club - IPC Shopping Centre Mutiara Damansara | Intermediate (3.0–3.49) | 4.00 | 29.00 | 7.25 |
| 2026-12-19 (Sat) | 8:00 PM | [(RM 15❗️) 3HR 8-11pm❄️ SATURDAY NIGHT SOCIAL FUN PLAY🥒 @Hyprground Sg Buloh](https://reclub.co/m/FPO2XF) | Selangor / Klang Valley — Shah Alam | Hyprground Sungai Buloh | Low Intermediate (2.5–2.99) | 3.00 | 15.00 | 5.00 |
| 2026-12-19 (Sat) | 8:00 PM | [FREE PADDLES, BALLS, COVER - 3HRS 002 x LIFETIME BALLS](https://reclub.co/m/GUR56H) | Selangor / Klang Valley — Petaling Jaya | Dink! Pickle Daily | Open / All Levels / Unspecified | 3.00 | 20.00 | 6.67 |
| 2026-12-19 (Sat) | 8:00 PM | [[RM20/4H+ \|👑 KING COURT/BOOMSTICK ST🦈\| INTERMEDIATE 2.5 ++ \| 7 PAX PER COURT](https://reclub.co/m/JTPQDE) | Selangor / Klang Valley — Puchong | Pickle Wave | Low Intermediate (2.5–2.99) | 4.50 | 20.00 | 4.44 |
| 2026-12-19 (Sat) | 8:00 PM | [(3 Hours - RM23) Klang King’s Court+Friendly Social Game/Advanced, Intermediate and Beginner Players](https://reclub.co/m/Q1L45P) | Selangor / Klang Valley — Klang | Pickle First Club | Advanced (3.5+) | 3.00 | 23.00 | 7.67 |
| 2026-12-19 (Sat) | 8:00 PM | [[Grand Opening Souled Out 2hrs 3 courts] Social Game 🔥 @ Souled Out Puchong X Franklin MY](https://reclub.co/m/RE7WQL) | Selangor / Klang Valley — Puchong | SouledOut Puchong | Open / All Levels / Unspecified | 3.00 | 20.00 | 6.67 |
| 2026-12-19 (Sat) | 8:00 PM | [【6 minutes】RM200 Cash Rewards for the King 👑 \| 3 Hours \| Competitive Play](https://reclub.co/m/TDC8D2) | KL City — Kuchai Lama | P3 Courts | Open / All Levels / Unspecified | 3.00 | 33.00 | 11.00 |
| 2026-12-19 (Sat) | 8:00 PM | [DINK SUM> Intermediate Social game with free Halal Dim Sum & Tea](https://reclub.co/m/XK0ZFR) | Selangor / Klang Valley — Seri Kembangan | Pickld | Intermediate (3.0–3.49) | 4.00 | 20.00 | 5.00 |
| 2026-12-19 (Sat) | 8:00 PM | [👑 3HRS [2.75+] KING COURT CHALLENGE \| LT PRO 48 \| + INTERMEDIATE SOCIAL 🔥P3 Kuchai \| ARRONAX MY](https://reclub.co/m/ZT4LHQ) | KL City — Kuchai Lama | P3 Courts | Low Intermediate (2.5–2.99) | 3.00 | 33.00 | 11.00 |
| 2026-12-19 (Sat) | 8:55 PM | [🌴[4hrs🫰RM32 Only]💚WITH KING COURT👑 91 SUBANG ☀️ INTERMEDIATE & SOCIAL🏓](https://reclub.co/m/B7X2OG) | Selangor / Klang Valley — Subang Jaya | 91 Pickle Ball Club House | Intermediate (3.0–3.49) | 4.00 | 32.00 | 8.00 |
| 2026-12-19 (Sat) | 8:55 PM | [🌴[3Hrs++✌🏻RM31] New Court 91 Hextar 📍 💚Intermediate & Social🏓](https://reclub.co/m/CBN5GT) | Selangor / Klang Valley — Petaling Jaya | 91 Pickleball Clubhouse @ Hextar World | Intermediate (3.0–3.49) | 3.00 | 31.00 | 10.33 |
| 2026-12-19 (Sat) | 8:55 PM | [❄️SUPER COMFY COURT❄️ [2HRS RM22] 6PAX/COURT🔥WEEKEND SOCIAL + INTERMEDIATE GAME🔥](https://reclub.co/m/R1BQ8S) | Selangor / Klang Valley — Shah Alam | Empire Pickle Club @ Kemuning Utama | Intermediate (3.0–3.49) | 2.00 | 22.00 | 11.00 |
| 2026-12-19 (Sat) | 9:00 PM | [[TOFU × TOMAZ \| 4HRS KING’S COURT SOCIAL BATTLE] 🔥 EESOY × 11SIX24 × LIFETIME 🔥](https://reclub.co/m/9F7Q9F) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Open / All Levels / Unspecified | 4.00 | 40.00 | 10.00 |
| 2026-12-19 (Sat) | 9:00 PM | [🔴🟡 [RM 8.88] THE JAR AFTER PARTY - WIN LUCKY DRAW PRIZES FROM SELANGOR FC \| SOCIAL PLAY @ THE JAR](https://reclub.co/m/EW3BO4) | Selangor / Klang Valley — Shah Alam | The Jar Pickleball | Open / All Levels / Unspecified | 3.00 | 8.88 | 2.96 |
| 2026-12-19 (Sat) | 9:00 PM | [[HSP] 3 HRS RM25🦉OWL CREW PIKEL SATURDAY NIGHT LIVE @ PICKLE HIVE, SHAH ALAM](https://reclub.co/m/SF2O5S) | Selangor / Klang Valley — Shah Alam | Pickle Hive | Open / All Levels / Unspecified | 3.00 | 25.00 | 8.33 |
| 2026-12-19 (Sat) | 9:00 PM | [CELEBRATION BIRTHDAY BOYY 🥳 ADMIN IPAN ❤️💙🤍🖤](https://reclub.co/m/UE0I9S) | Selangor / Klang Valley — Seri Kembangan | Double Bounce Balakong (Dbb) | Open / All Levels / Unspecified | 3.00 | 25.00 | 8.33 |
| 2026-12-19 (Sat) | 9:00 PM | [⚔️SATURDAY CHALLENGE COURT + QUEEN'S COURT & PADDLE SADDLE 🔥 SUPRISE GIFT FOR LUCKY WINNER💥!](https://reclub.co/m/XDHIY2) | Selangor / Klang Valley — Tropicana | Ancubic Pickleball Club | Open / All Levels / Unspecified | 2.50 | 18.00 | 7.20 |
| 2026-12-19 (Sat) | 9:30 PM | [🔥PBD•⚔️☠️3HRS LADDERS WAR: CLIMB OR DIE☠️⚔️‼️RM22‼️@CROSS COURT SUBANG](https://reclub.co/m/CDFD8Q) | Selangor / Klang Valley — Subang Jaya | Cross court | Open / All Levels / Unspecified | 3.00 | 22.00 | 7.33 |
| 2026-12-19 (Sat) | 10:00 PM | [PPP Social Play Disember 19/12/26](https://reclub.co/m/5MCF1P) | KL City — Kuala Lumpur | P3 Midah | Open / All Levels / Unspecified | 2.50 | 19.00 | 7.60 |
| 2026-12-19 (Sat) | 10:00 PM | [Sat 10PM BALL MACHINE DRILLING SESSION @ Pickle Vibe Kepong](https://reclub.co/m/YWP1PM) | KL City — Kepong | The Pickle Vibe @ Kepong | Open / All Levels / Unspecified | 2.00 | 65.00 | 32.50 |
| 2026-12-20 (Sun) | 6:55 AM | [RM12 only EARLYWORMS session @DINK2 SUNDAY EDITION](https://reclub.co/m/N8ILCP) | Selangor / Klang Valley — Petaling Jaya | DINK2 Pickleball courts | Open / All Levels / Unspecified | 2.00 | 12.00 | 6.00 |
| 2026-12-20 (Sun) | 6:55 AM | [🌞BEGINNER PICKLEBALL COACHING \| CERTIFIED COACH](https://reclub.co/m/YN4M7S) | KL City — Bukit Jalil | Pickle Pop Club @ Bukit Jalil | Beginner (<2.5) | 1.00 | — | — |
| 2026-12-20 (Sun) | 7:00 AM | [【FOCUS DRILLS-DROP&RESETS】until Master v Coach Jack](https://reclub.co/m/5J6FPB) | KL City — Kuchai Lama | P3 Courts | Low Intermediate (2.5–2.99) | 2.00 | 55.00 | 27.50 |
| 2026-12-20 (Sun) | 7:00 AM | [KL • THE RM9 BREAKFAST RALLY ☕️](https://reclub.co/m/7CEDKS) | Selangor / Klang Valley — Ampang Selangor | Apex Pickleball | Open / All Levels / Unspecified | 2.00 | 9.00 | 4.50 |
| 2026-12-20 (Sun) | 7:00 AM | [Pickle Pagi and Fun Social Rallies with Paddleton 🐻](https://reclub.co/m/9K6LM2) | Selangor / Klang Valley — Petaling Jaya | Brio Social Club | Open / All Levels / Unspecified | 2.00 | 15.00 | 7.50 |
| 2026-12-20 (Sun) | 7:00 AM | [🐦 Early Bird Monsters 🐦 [7 - 9am x Sun:Day x Pickle Human, Segambut]](https://reclub.co/m/G4QS8D) | KL City — Kepong | Pickle Human @Kepong | Open / All Levels / Unspecified | 2.00 | 15.00 | 7.50 |
| 2026-12-20 (Sun) | 7:00 AM | [RM10 - 5Hrs Sunday Morning Competitive & Casual Games](https://reclub.co/m/JH40JG) | Selangor / Klang Valley — Seri Kembangan | Pickle Valley 2 , Balakong | Open / All Levels / Unspecified | 5.00 | 10.00 | 2.00 |
| 2026-12-20 (Sun) | 7:00 AM | [SUN 7AM, BALL MACHINE DRILLING SESSION @ Pickle Vibe Kepong](https://reclub.co/m/MPBB2G) | KL City — Kepong | The Pickle Vibe @ Kepong | Open / All Levels / Unspecified | 2.00 | 65.00 | 32.50 |
| 2026-12-20 (Sun) | 7:00 AM | [DRILL ALL LEVEL](https://reclub.co/m/MPSZSO) | Selangor / Klang Valley — Klang | Klang Executive Club | Open / All Levels / Unspecified | 3.00 | 25.00 | 8.33 |
| 2026-12-20 (Sun) | 7:00 AM | [🫧🫟 🌷Sunday mode ON🌸](https://reclub.co/m/S5526T) | Selangor / Klang Valley — Shah Alam | Pickleball Playground | Open / All Levels / Unspecified | 2.00 | 20.00 | 10.00 |
| 2026-12-20 (Sun) | 7:00 AM | [2 hours🌻RM15 🌼Sunday Social Game 🌻](https://reclub.co/m/U68Q8G) | Selangor / Klang Valley — Puchong | Pickle Wave | Open / All Levels / Unspecified | 2.00 | 15.00 | 7.50 |
| 2026-12-20 (Sun) | 7:55 AM | [🌞👑[RM12/15/19] EARLY BIRD RM10/13/17 - 2/3/4 HRS 🏆 WINNER STAY 🔥💦](https://reclub.co/m/7XWOTC) | KL City — Bukit Jalil | Pickle Pop Club @ Bukit Jalil | Open / All Levels / Unspecified | 4.00 | 19.00 | 4.75 |
| 2026-12-20 (Sun) | 7:55 AM | [❤️‍🔥WOW❤️‍🔥KING 👑COURT 🤩ONLY RM6🧨 2Hr🤫](https://reclub.co/m/OW5TGT) | KL City — Cheras KL | Alpha Genz Club ( Pickleball Sports Centre ) | Open / All Levels / Unspecified | 2.00 | 6.00 | 3.00 |
| 2026-12-20 (Sun) | 8:00 AM | [Sun Morning Pickle Sweat 2Hr @ The hood](https://reclub.co/m/077K9I) | KL City — Chow Kit | The Hood | Open / All Levels / Unspecified | 2.00 | 28.00 | 14.00 |
| 2026-12-20 (Sun) | 8:00 AM | [🔥💰18 MYR ⏰ 4 HOURS 🔥 SUPER SUNDAY X Armor Sports Social Session](https://reclub.co/m/TF488C) | Selangor / Klang Valley — Seri Kembangan | Double Bounce Balakong (Dbb) | Low Intermediate (2.5–2.99) | 4.00 | 18.00 | 4.50 |
| 2026-12-20 (Sun) | 8:00 AM | [🏓 3 HRS RM10 HAPPY SOCIAL GAME 🏓](https://reclub.co/m/TNHA1R) | Selangor / Klang Valley — Petaling Jaya | Dink! Pickle Daily | Open / All Levels / Unspecified | 3.00 | 10.00 | 3.33 |
| 2026-12-20 (Sun) | 8:00 AM | [🏓 3 HRS RM10 HAPPY SOCIAL GAME 🏓](https://reclub.co/m/VZR808) | Selangor / Klang Valley — Petaling Jaya | The Backyard Pickleball | Open / All Levels / Unspecified | 3.00 | 10.00 | 3.33 |
| 2026-12-20 (Sun) | 8:00 AM | [[4 ⏰ RM 10 Morning Buffet Play King Court Unlimited Stay](https://reclub.co/m/YBIZ43) | Selangor / Klang Valley — Tropicana | Ancubic pickle club | Beginner (<2.5) | 4.00 | 10.00 | 2.50 |
| 2026-12-20 (Sun) | 8:55 AM | [[FULL/3H] DWP - DINKEDIN WEEKEND PLAYGROUND ● POWERED BY PICKLELUXX & FITBAR ● GPA 9AM - 12PM](https://reclub.co/m/GPJ8L5) | Selangor / Klang Valley — Subang Jaya | Grand Pickleball Arena (GPA) | Open / All Levels / Unspecified | 3.00 | 8.00 | 2.67 |
| 2026-12-20 (Sun) | 8:55 AM | [🌞👑[RM12/15] EARLY BIRD RM10/13 - 2/3 HRS 🏆 WINNER STAY 🔥💦](https://reclub.co/m/NDSK4R) | KL City — Bukit Jalil | Pickle Pop Club @ Bukit Jalil | Open / All Levels / Unspecified | 3.00 | 15.00 | 5.00 |
| 2026-12-20 (Sun) | 9:00 AM | [Pickleball Social Session with Cool Pipols 🦅](https://reclub.co/m/0L7ITR) | Selangor / Klang Valley — Petaling Jaya | PadelKu Megah | Open / All Levels / Unspecified | 2.00 | 15.00 | 7.50 |
| 2026-12-20 (Sun) | 9:00 AM | [[20/12][Pickle Paddle Pop][9am-11am]🥒Social Game x 👽Alien Pickleball House🥒](https://reclub.co/m/9SEERP) | Selangor / Klang Valley — Seri Kembangan | Pickle Padel Pop | Low Intermediate (2.5–2.99) | 2.00 | 18.00 | 9.00 |
| 2026-12-20 (Sun) | 9:00 AM | [[PICKLEBALL CLINIC] From Basics to Better Play](https://reclub.co/m/KMA4OC) | Selangor / Klang Valley — Cyberjaya | Pickle Garden CVR | Open / All Levels / Unspecified | 2.00 | 50.00 | 25.00 |
| 2026-12-20 (Sun) | 9:00 AM | [🌈 [3.0 DRILL] ▪️ Guided Dynamic Drill ▪️ 2 Hours▪️📍 P3, Kuchai Lama 🤝 Arronax](https://reclub.co/m/R6VORN) | KL City — Kuchai Lama | P3 Courts | Low Intermediate (2.5–2.99) | 2.00 | 40.00 | 20.00 |
| 2026-12-20 (Sun) | 9:00 AM | [🏓 KL • TMTP TRAINING LAB • FOREHAND/BACKHAND DRIVE TO DOMINATE 🔥🏓](https://reclub.co/m/WMDMM4) | Selangor / Klang Valley — Ampang Selangor | Apex Pickleball | Low Intermediate (2.5–2.99) | 2.00 | 25.00 | 12.50 |
| 2026-12-20 (Sun) | 9:00 AM | [RM12 for 3 HOURS💥 Pickle Nation Open Play 💥](https://reclub.co/m/XBHQ7V) | Selangor / Klang Valley — Shah Alam | Pickle Nation Malaysia | Open / All Levels / Unspecified | 3.00 | 12.00 | 4.00 |
| 2026-12-20 (Sun) | 9:55 AM | [🌞👑[RM12] EARLY BIRD RM10 - 2 HRS 🏆 WINNER STAY 🔥💦](https://reclub.co/m/PCZL5D) | KL City — Bukit Jalil | Pickle Pop Club @ Bukit Jalil | Open / All Levels / Unspecified | 2.00 | 12.00 | 6.00 |
| 2026-12-20 (Sun) | 10:00 AM | [Sunday Winner Courts And Social Courts - Play, Win, Stay , Repeat ‼️](https://reclub.co/m/CB19AP) | KL City — Dutamas / Solaris | Picklestop | Open / All Levels / Unspecified | 4.00 | 18.00 | 4.50 |
| 2026-12-20 (Sun) | 10:00 AM | [🏓 20/12 Kids Foundation Series : W2, 10am-11am](https://reclub.co/m/E7K3VL) | KL City — TTDI | Mypickle Lifetime | Open / All Levels / Unspecified | 1.00 | 85.00 | 85.00 |
| 2026-12-20 (Sun) | 10:00 AM | [Master the basic kitchen dink with proper footwork and skills @Backyard Pickleball](https://reclub.co/m/GRRYKG) | Selangor / Klang Valley — Puchong | Pickle Wave | Open / All Levels / Unspecified | 2.00 | 65.00 | 32.50 |
| 2026-12-20 (Sun) | 10:00 AM | [3HRS Social Pickle w/ Pickle No-Cap! Club #104.2 [The Lakeview Club][Subang Jaya]](https://reclub.co/m/LY94KV) | Selangor / Klang Valley — Subang Jaya | The Lakeview Club | Open / All Levels / Unspecified | 3.00 | 15.00 | 5.00 |
| 2026-12-20 (Sun) | 10:00 AM | [RM15 2Hours Morning Rally Session x Ultra Sports Center](https://reclub.co/m/ORTL1Y) | Selangor / Klang Valley — Selayang | Ultra Sports Center - 168 Park Mall Selayang | Open / All Levels / Unspecified | 2.00 | 15.00 | 7.50 |
| 2026-12-20 (Sun) | 10:00 AM | [3hrs 7 per Court RM30!!🔥🔥Sundays Games](https://reclub.co/m/VBM886) | Selangor / Klang Valley — USJ | The Loft Sports | Open / All Levels / Unspecified | 3.00 | 30.00 | 10.00 |
| 2026-12-20 (Sun) | 10:00 AM | [Intermediate game @ Klang](https://reclub.co/m/ZS3C87) | Selangor / Klang Valley — Klang | KPM MALL | Intermediate (3.0–3.49) | 2.00 | 22.00 | 11.00 |
| 2026-12-20 (Sun) | 10:55 AM | [Random Sunday Game 😀](https://reclub.co/m/9L83HZ) | Selangor / Klang Valley — Puchong | SouledOut Puchong | Low Intermediate (2.5–2.99) | 2.00 | 10.00 | 5.00 |
| 2026-12-20 (Sun) | 10:55 AM | [Random Sunday Game](https://reclub.co/m/W1CCYN) | Selangor / Klang Valley — Puchong | SouledOut Puchong | Low Intermediate (2.5–2.99) | 2.00 | 10.00 | 5.00 |
| 2026-12-20 (Sun) | 11:00 AM | [[2HR][RM30][NOVICE / BEGINNER][SOCIAL] Weekend Brunch Open Play](https://reclub.co/m/9YHC8N) | KL City — Damansara Heights | The Pxp Pickleball Club | Open / All Levels / Unspecified | 2.00 | 30.00 | 15.00 |
| 2026-12-20 (Sun) | 11:00 AM | [Kids: Junior Pickleball Club](https://reclub.co/m/GJC6WF) | KL City — Damansara Heights | The Pxp Pickleball Club | Open / All Levels / Unspecified | 1.00 | 45.00 | 45.00 |
| 2026-12-20 (Sun) | 11:00 AM | [SUNDAY 3HRS INTERMEDIATE 2.75+ (4 COURTS) 🥒 @ BASE PICKLE & PADEL](https://reclub.co/m/VR64VW) | Selangor / Klang Valley — Petaling Jaya | Base - Pickleball & Padel | Low Intermediate (2.5–2.99) | 3.00 | 35.00 | 11.67 |
| 2026-12-20 (Sun) | 12:00 PM | [【BEGINNER-FRIENDLY】Guided Drilling Session + Guided Play 🏓](https://reclub.co/m/KSFTWP) | Selangor / Klang Valley — Ampang Selangor | Apex Pickleball | Beginner (<2.5) | 2.00 | 35.00 | 17.50 |
| 2026-12-20 (Sun) | 12:55 PM | [【3HR RM20】 DEMO RPM JADE TESTING🌴TGIS SOCIAL FUN DAY🌴](https://reclub.co/m/YZPLTO) | Selangor / Klang Valley — Petaling Jaya | The Backyard Pickleball | Open / All Levels / Unspecified | 3.00 | 20.00 | 6.67 |
| 2026-12-20 (Sun) | 1:00 PM | [🏆2.8+ [3HRS] 2 KING COURT CHALLENGE + COMPETITIVE SOCIAL GAME 🔥](https://reclub.co/m/Y3Y3WR) | KL City — Chow Kit | The Hood | Low Intermediate (2.5–2.99) | 3.00 | 28.00 | 9.33 |
| 2026-12-20 (Sun) | 2:00 PM | [RM12 for 3 HOURS💥 Pickle Nation Open Play 💥](https://reclub.co/m/ASGHXY) | Selangor / Klang Valley — Shah Alam | Pickle Nation Malaysia | Open / All Levels / Unspecified | 3.00 | 12.00 | 4.00 |
| 2026-12-20 (Sun) | 2:00 PM | [(3H) RM10 Meldak X Sapc Social Games All Level](https://reclub.co/m/CERUZX) | Selangor / Klang Valley — Shah Alam | Grand Rally Pickleball Shah Alam | Open / All Levels / Unspecified | 3.00 | 10.00 | 3.33 |
| 2026-12-20 (Sun) | 2:00 PM | [[3HR][RM40][FEMALE][DUPR] Under DUPR 3.0 Female Open Play](https://reclub.co/m/D1VYTN) | KL City — Damansara Heights | The Pxp Pickleball Club | Intermediate (3.0–3.49) | 3.00 | 40.00 | 13.33 |
| 2026-12-20 (Sun) | 2:00 PM | [[JPC] 💥 Sejiwa - King of Court 3.0 Above + Social! Sunday Session ! 3 Hours x Arronax](https://reclub.co/m/DV0ERH) | Selangor / Klang Valley — Cyberjaya | SEJIWA Social Club Pickleball | Open / All Levels / Unspecified | 3.00 | 29.00 | 9.67 |
| 2026-12-20 (Sun) | 2:00 PM | [(3H) RM10 SAPC x Meldak Social Games all levels](https://reclub.co/m/E9CIEF) | Selangor / Klang Valley — Shah Alam | Grand Rally Pickleball Shah Alam | Open / All Levels / Unspecified | 3.00 | 10.00 | 3.33 |
| 2026-12-20 (Sun) | 2:00 PM | [Drilling/Practice Session](https://reclub.co/m/F4WJVP) | KL City — Bukit Jalil | Pickle Pop Club @ Bukit Jalil | Open / All Levels / Unspecified | 2.00 | 45.00 | 22.50 |
| 2026-12-20 (Sun) | 2:00 PM | [[HSP] 3 HRS SUNDAY FUN DAY 🎉 @ GRAND RALLY, SHAH ALAM X AETHERION](https://reclub.co/m/J85UX2) | Selangor / Klang Valley — Shah Alam | Grand Rally Pickleball Shah Alam | Open / All Levels / Unspecified | 3.00 | 20.00 | 6.67 |
| 2026-12-20 (Sun) | 2:00 PM | [[3HR][RM40][Competitve][DUPR] 2.5+ DUPR Intermediate Mix Open Play](https://reclub.co/m/PBIQJ4) | KL City — Damansara Heights | The Pxp Pickleball Club | Low Intermediate (2.5–2.99) | 3.00 | 40.00 | 13.33 |
| 2026-12-20 (Sun) | 2:00 PM | [[RM18] 2Hr Social Kepong Pickle Human Sun ✨ Let’s have fun and sweat together!](https://reclub.co/m/YUHYT8) | KL City — Segambut | Pickle Human Rooftop @Segambut | Open / All Levels / Unspecified | 2.00 | 18.00 | 9.00 |
| 2026-12-20 (Sun) | 3:00 PM | [[3HRS] All Level Social Game With Pickle&Chill](https://reclub.co/m/1H3DTQ) | KL City — Dutamas / Solaris | Picklestop | Open / All Levels / Unspecified | 3.00 | 20.00 | 6.67 |
| 2026-12-20 (Sun) | 3:00 PM | [[PLAYA @ Hextar World] 🎄CHRISTMAS Fixed Partner Women’s Game - Hosted by SY² 🎄](https://reclub.co/m/5BDJJG) | Selangor / Klang Valley — Petaling Jaya | PLAYA Racquet Club @ Hextar World | Open / All Levels / Unspecified | 3.00 | 35.00 | 11.67 |
| 2026-12-20 (Sun) | 3:00 PM | [[2HR][FREE][PARENTS, CHILDREN 10 AND ABOVE] HOLIDAY SPECIAL: TYPTI DISCOVERY](https://reclub.co/m/9VGJUK) | KL City — Damansara Heights | The Pxp Pickleball Club | Open / All Levels / Unspecified | 2.00 | — | — |
| 2026-12-20 (Sun) | 3:00 PM | [Sun 3pm - 5pm Grand Rally [RM15] - Intermediate](https://reclub.co/m/CZ8P0V) | Selangor / Klang Valley — Shah Alam | Grand Rally Pickleball Shah Alam | Intermediate (3.0–3.49) | 2.00 | 15.00 | 7.50 |
| 2026-12-20 (Sun) | 3:00 PM | [Friendly Social in Kota Damansara x Franklin 🟡](https://reclub.co/m/H3U2F3) | Selangor / Klang Valley — Petaling Jaya | Central Park Dataran Sunway | Open / All Levels / Unspecified | 2.00 | 22.00 | 11.00 |
| 2026-12-20 (Sun) | 3:00 PM | [❄️SUPER COMFY COURT❄️ [3HRS RM15] 🔥WEEKEND SOCIAL + INTERMEDIATE GAME](https://reclub.co/m/KYQ4G9) | Selangor / Klang Valley — Shah Alam | Empire Pickle Club @ Kemuning Utama | Intermediate (3.0–3.49) | 3.00 | 15.00 | 5.00 |
| 2026-12-20 (Sun) | 3:00 PM | [🌊3HRS Smashing Session with Wave Smashers 🌊](https://reclub.co/m/SWSFGQ) | Selangor / Klang Valley — USJ | Pickle Haven USJ | Open / All Levels / Unspecified | 3.00 | 28.00 | 9.33 |
| 2026-12-20 (Sun) | 4:00 PM | [[PJ] [INTERMEDIATE PLAY] ][SELKIRK PADDLE TESTING - BOOMSTICK ST]](https://reclub.co/m/8UUTB5) | Selangor / Klang Valley — Petaling Jaya | Pickletime PJ | Intermediate (3.0–3.49) | 3.00 | 25.00 | 8.33 |
| 2026-12-20 (Sun) | 4:00 PM | [🥳 PV Year End Community Day 🙌🏼 [Free]](https://reclub.co/m/9XBF9J) | Selangor / Klang Valley — Tropicana | Ancubic pickle club | Open / All Levels / Unspecified | 1.00 | 20.00 | 20.00 |
| 2026-12-20 (Sun) | 4:00 PM | [🔥 RM 22 🔥 ADI Pickle Christmas Special! 🎄*🎉🎉LUCKY DRAW!🎉🎉*](https://reclub.co/m/BOQ1E1) | Selangor / Klang Valley — Petaling Jaya | The Backyard Training | Open / All Levels / Unspecified | 3.00 | 22.00 | 7.33 |
| 2026-12-20 (Sun) | 4:00 PM | [👑LADIES WEEKEND SOCIAL GAME SUNDATE📍THE HOOD KL](https://reclub.co/m/GTV0L8) | KL City — Chow Kit | The Hood | Open / All Levels / Unspecified | 2.00 | 20.00 | 10.00 |
| 2026-12-20 (Sun) | 4:00 PM | [KINGS COURT \| SOCIAL [3 HRS] EARLY BIRD RM24 \| THE HOOD \| LIFETIME LT48 PRO🏓✨](https://reclub.co/m/P7Y5GO) | KL City — Chow Kit | The Hood | Open / All Levels / Unspecified | 3.00 | 24.00 | 8.00 |
| 2026-12-20 (Sun) | 4:00 PM | [🔥 2HR/3HR COMPETITIVE PLAY ⭐️ PIU PIU SUNDAY 🔥 Powered by Franklin MY](https://reclub.co/m/Q1RMWE) | Selangor / Klang Valley — Petaling Jaya | PJ Collective | Open / All Levels / Unspecified | 2.00 | 28.00 | 14.00 |
| 2026-12-20 (Sun) | 5:00 PM | [Coaching/Drilling + Footwork session](https://reclub.co/m/E15S31) | Selangor / Klang Valley — Seri Kembangan | Double Bounce Balakong (Dbb) | Open / All Levels / Unspecified | 3.00 | 85.00 | 28.33 |
| 2026-12-20 (Sun) | 5:00 PM | [🎉🎊🎁 #7 PickleXmas 🎄PickleBall 🏓 + ☃️Xmas Party 🎅🏻](https://reclub.co/m/GP3F2B) | KL City — Kuchai Lama | Hyprground Courtyard Kuchai Lama | Open / All Levels / Unspecified | 3.00 | 50.00 | 16.67 |
| 2026-12-20 (Sun) | 5:15 PM | [⭐️ PV COMMUNITY DAY [RM20] 🤩 Open Play ⭐️ All Level 🎁 LUCKY DRAW ⭐️Selkirk Paddle Testing](https://reclub.co/m/I0TYIH) | Selangor / Klang Valley — Tropicana | Ancubic pickle club | Open / All Levels / Unspecified | 2.00 | 20.00 | 10.00 |
| 2026-12-20 (Sun) | 7:00 PM | [🎄PICKLEMATES XMAS SPECIAL: Buffet, Paddle Giveaway, Prizes & Mini Games 🎅🏻](https://reclub.co/m/767CZT) | KL City — Kuala Lumpur | Pickle Loft Bandar Sri Damansara | Open / All Levels / Unspecified | 3.50 | 60.00 | 17.14 |
| 2026-12-20 (Sun) | 7:00 PM | [🔥 COMPETITIVE 002 FORMAT \| 7 PAX PER COURT \| WINNER STAY \| BLISS X FRANKLIN](https://reclub.co/m/CR6LTA) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Intermediate (3.0–3.49) | 2.00 | 18.00 | 9.00 |
| 2026-12-20 (Sun) | 7:00 PM | [💥 3 Hours Competitive Sunday Social Game [Powered by Arronax Malaysia]](https://reclub.co/m/O40VZ4) | KL City — Kuala Lumpur | P3 Midah | Low Intermediate (2.5–2.99) | 3.00 | 25.00 | 8.33 |
| 2026-12-20 (Sun) | 7:55 PM | [🌴[4Hrs+✌🏻RM34 Only ]💚WITH KING COURT👑TOMAZ JOOLA☀️Intermediate & Social🏓](https://reclub.co/m/022KEA) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Intermediate (3.0–3.49) | 4.00 | 34.00 | 8.50 |
| 2026-12-20 (Sun) | 7:55 PM | [【3HR+🔥RM25】 RPM JADE PADDLE TEST💥KING COURT CHALLENGE💥 SOCIAL NIGHT](https://reclub.co/m/M3PHZF) | Selangor / Klang Valley — Petaling Jaya | The Backyard Pickleball | Open / All Levels / Unspecified | 3.50 | 25.00 | 7.14 |
| 2026-12-20 (Sun) | 7:55 PM | [[4H] King court winner stay Boomstick st demo + Dim Sum Ice Tea Social Game](https://reclub.co/m/VIZRJ6) | Selangor / Klang Valley — Seri Kembangan | PICKLD | Open / All Levels / Unspecified | 4.00 | 20.00 | 5.00 |
| 2026-12-20 (Sun) | 8:00 PM | [[6 minutes] 🔥 3.0+ WOMENS DOUBLE 🔥\| 3 hours \| BY mumu](https://reclub.co/m/20AMFW) | KL City — Kuchai Lama | P3 Courts | Intermediate (3.0–3.49) | 3.00 | 33.00 | 11.00 |
| 2026-12-20 (Sun) | 8:00 PM | [[RM16/3H+\| 👑KING COURT👑\| INTERMEDIATE \| 7 PAX/C - POWERED BY SELKIRK “FREE ST/OMNI PADDLE TESTING”](https://reclub.co/m/4OJ72D) | Selangor / Klang Valley — Puchong | Pickle Wave | Low Intermediate (2.5–2.99) | 3.00 | 16.00 | 5.33 |
| 2026-12-20 (Sun) | 8:00 PM | [[SOCIAL+] WEEKEND AIN’T OVER YET \| 3 HOURS SOCIAL PLAY @ GPA](https://reclub.co/m/55CXTZ) | Selangor / Klang Valley — Subang Jaya | Grand Pickleball Arena (GPA) | Open / All Levels / Unspecified | 3.00 | 23.00 | 7.67 |
| 2026-12-20 (Sun) | 8:00 PM | [KING COURT COMPETITIVE SOCIAL (WINNER STAY)](https://reclub.co/m/JWLY8Y) | KL City — Chow Kit | The Hood | Low Intermediate (2.5–2.99) | 2.00 | 25.00 | 12.50 |
| 2026-12-20 (Sun) | 8:00 PM | [🔥WEEKEND 4HRS PICKLEBALL BUFFET🔥 X PICKLESTOP](https://reclub.co/m/PE1BZ3) | KL City — Dutamas / Solaris | Picklestop | Open / All Levels / Unspecified | 4.00 | 23.00 | 5.75 |
| 2026-12-20 (Sun) | 8:00 PM | [(2H/RM20) KEPONG WEEKEND \| 👑KING COURT + SOCIAL (POWERED by ARRONAX MY)](https://reclub.co/m/PZR066) | KL City — Segambut | Pickle Human Rooftop @Segambut | Beginner (<2.5) | 2.00 | 20.00 | 10.00 |
| 2026-12-20 (Sun) | 8:00 PM | [3HRS! [RM27] King Court 👑 Win 2hrs FREE! Paddle Test by Dink Lab - Intermediate & Social Game 🍨](https://reclub.co/m/QKT7CG) | Selangor / Klang Valley — Mutiara Damansara | Brio Social Club - IPC Shopping Centre Mutiara Damansara | Intermediate (3.0–3.49) | 3.00 | 27.00 | 9.00 |
| 2026-12-20 (Sun) | 8:00 PM | [[6 minutes] 3.0+ 🔥 Challenge the King Court 🔥“LT Ball”(3 hours) By mumu](https://reclub.co/m/S6HRTV) | KL City — Kuchai Lama | P3 Courts | Intermediate (3.0–3.49) | 3.00 | 33.00 | 11.00 |
| 2026-12-20 (Sun) | 8:00 PM | [(Hyprground PJ 🧡) Skilled Intermediate GAME - 🎯](https://reclub.co/m/TSAS9I) | Selangor / Klang Valley — Petaling Jaya | Hyprground Pickleball S19 | Beginner (<2.5) | 2.00 | 20.00 | 10.00 |
| 2026-12-20 (Sun) | 8:00 PM | [[HSP X DEPC] SUNDAY NIGHT COLLECTIVE @ PLAYA PARC SUBANG](https://reclub.co/m/Y8QBHF) | Selangor / Klang Valley — Petaling Jaya | PLAYA Racquet Club@ Parc Subang | Open / All Levels / Unspecified | 3.00 | 28.00 | 9.33 |
| 2026-12-20 (Sun) | 8:55 PM | [🌴[4Hrs+✌🏻RM29 Only ]💚WITH KING COURT👑JOOLA TOMAZ☀️Intermediate & Social🏓](https://reclub.co/m/NFEOMN) | Selangor / Klang Valley — USJ | Tomaz Pickleball Club | Intermediate (3.0–3.49) | 4.00 | 29.00 | 7.25 |
| 2026-12-20 (Sun) | 8:55 PM | [🌴[3Hrs++✌🏻RM31] New Court 91 Hextar 📍 💚Intermediate & Social🏓](https://reclub.co/m/QWAPKO) | Selangor / Klang Valley — Petaling Jaya | 91 Pickleball Clubhouse @ Hextar World | Intermediate (3.0–3.49) | 3.00 | 31.00 | 10.33 |
| 2026-12-20 (Sun) | 9:00 PM | [🫪APPC 3HRS WINNER STAY 👑](https://reclub.co/m/AUAJCY) | KL City — Kuala Lumpur | Urban Pickle | Open / All Levels / Unspecified | 3.00 | 23.00 | 7.67 |
| 2026-12-20 (Sun) | 9:00 PM | [🪜3H Ladder Game with Cybervibe V158](https://reclub.co/m/NWS52N) | Selangor / Klang Valley — Cyberjaya | Hyprground Pickleball Cyberjaya | Low Intermediate (2.5–2.99) | 3.00 | 26.00 | 8.67 |
| 2026-12-20 (Sun) | 9:00 PM | [[3hrs] GAME ON🔥SNAKE & LADDERS 🐍🪜](https://reclub.co/m/YLCY5W) | Selangor / Klang Valley — Subang Jaya | Racquet Club Puchong "RCP" (Badminton & Pickleball Courts) | Open / All Levels / Unspecified | 3.00 | 25.00 | 8.33 |

## 4. Primary Window Analytics (Dec 17–20, 2026)

### Pricing Summary (MYR/session & MYR/hour)

| Segment | Meets | Priced | Median | Mean | P25–P75 | Min–Max |
|---|---:|---:|---:|---:|---:|---:|
| **Overall — MYR / Session** | 543 | 530 | MYR 23.00 | MYR 35.55 | MYR 18.00–MYR 33.00 | MYR 6.00–MYR 500.00 |
| KL City — MYR / Session | 182 | 175 | MYR 25.00 | MYR 41.89 | MYR 18.50–MYR 55.00 | MYR 6.00–MYR 220.00 |
| Selangor / KV — MYR / Session | 361 | 355 | MYR 22.00 | MYR 32.42 | MYR 18.00–MYR 30.00 | MYR 6.00–MYR 500.00 |
| **Overall — MYR / Hour** | 543 | 530 | MYR 9.00 | MYR 18.14 | MYR 6.67–MYR 12.50 | MYR 2.00–MYR 250.00 |
| KL City — MYR / Hour | 182 | 175 | MYR 10.00 | MYR 23.38 | MYR 6.67–MYR 23.75 | MYR 2.50–MYR 130.00 |
| Selangor / KV — MYR / Hour | 361 | 355 | MYR 9.00 | MYR 15.56 | MYR 6.67–MYR 11.67 | MYR 2.00–MYR 250.00 |

- **Session Duration**: 543/543 meets with parsed duration — Median `2.50 hrs`, Mean `2.54 hrs` (Range `1.00–6.00 hrs`).
- **Excluding 1-to-1 / Private Coaching (`n = 495` open-play / group meets)**: Median `MYR 22.00/sess` (Mean `MYR 27.63`), Median `MYR 8.67/hr` (Mean `MYR 11.98/hr`).

### Price Band Distributions

**MYR / Session Bands** (n = 530 priced, 13 unpriced):

| Band (MYR/session) | Count | Share (%) |
|---|---:|---:|
| <20 | 168 | 31.70% |
| 20-24 | 108 | 20.38% |
| 25-29 | 84 | 15.85% |
| 30-34 | 47 | 8.87% |
| 35-39 | 29 | 5.47% |
| 40+ | 94 | 17.74% |

**MYR / Hour Bands** (n = 530 priced, 13 unpriced):

| Band (MYR/hr) | Count | Share (%) |
|---|---:|---:|
| <8 | 204 | 38.49% |
| 8-10 | 83 | 15.66% |
| 10-12 | 91 | 17.17% |
| 12-15 | 46 | 8.68% |
| 15+ | 106 | 20.00% |

### DUPR / Skill Tier Distribution

| Skill Bucket | Count | Share (%) | Priced | Median MYR/sess | Mean MYR/sess | Median MYR/hr | Mean MYR/hr |
|---|---:|---:|---:|---:|---:|---:|---:|
| Open / All Levels / Unspecified | 333 | 61.33% | 324 | MYR 22.00 | MYR 32.48 | MYR 8.33 | MYR 16.90 |
| Beginner (<2.5) | 34 | 6.26% | 31 | MYR 22.00 | MYR 31.06 | MYR 10.00 | MYR 18.80 |
| Low Intermediate (2.5–2.99) | 113 | 20.81% | 112 | MYR 25.50 | MYR 48.60 | MYR 10.00 | MYR 25.09 |
| Intermediate (3.0–3.49) | 58 | 10.68% | 58 | MYR 27.50 | MYR 29.24 | MYR 9.84 | MYR 11.61 |
| Advanced (3.5+) | 5 | 0.92% | 5 | MYR 32.00 | MYR 43.20 | MYR 10.67 | MYR 14.93 |

### Time & Format Splits

| Dimension / Segment | Count | Share (%) | Median MYR/sess | Mean MYR/sess | Median MYR/hr | Mean MYR/hr |
|---|---:|---:|---:|---:|---:|---:|
| Day: Weekday | 343 | 63.17% | MYR 24.00 | MYR 36.39 | MYR 9.67 | MYR 19.19 |
| Day: Weekend | 200 | 36.83% | MYR 22.00 | MYR 34.08 | MYR 8.33 | MYR 16.31 |
| Window: Peak (After 6pm / Weekend) | 394 | 72.56% | MYR 25.00 | MYR 32.03 | MYR 9.00 | MYR 15.04 |
| Window: Off-Peak (Weekday <6pm) | 149 | 27.44% | MYR 20.00 | MYR 44.62 | MYR 9.00 | MYR 26.16 |
| Format: Social | 382 | 70.35% | MYR 22.00 | MYR 27.22 | MYR 8.33 | MYR 12.31 |
| Format: King Court | 57 | 10.50% | MYR 26.00 | MYR 26.02 | MYR 8.67 | MYR 8.60 |
| Format: DUPR-Rated | 56 | 10.31% | MYR 26.50 | MYR 32.04 | MYR 10.16 | MYR 13.25 |
| Format: Coaching / Drill | 48 | 8.84% | MYR 100.00 | MYR 116.87 | MYR 65.00 | MYR 81.48 |

*Format tag mentions (non-exclusive)*: Social `452`, King Court `57`, DUPR-Rated `66`, Coaching/Drill `92`, Ladder `37`, Competitive/Challenge `86`.

### Geography & Venue Concentration

**Top Sub-Areas:**

| Sub-Area | Region | Meets | Share (%) | Median MYR/sess | Median MYR/hr |
|---|---|---:|---:|---:|---:|
| Petaling Jaya | Selangor / Klang Valley | 67 | 12.34% | MYR 26.00 | MYR 11.00 |
| Shah Alam | Selangor / Klang Valley | 46 | 8.47% | MYR 18.00 | MYR 7.50 |
| USJ | Selangor / Klang Valley | 44 | 8.10% | MYR 26.50 | MYR 9.00 |
| Kuala Lumpur | KL City | 35 | 6.45% | MYR 38.00 | MYR 12.67 |
| Subang Jaya | Selangor / Klang Valley | 32 | 5.89% | MYR 23.50 | MYR 8.00 |
| Kuchai Lama | KL City | 29 | 5.34% | MYR 33.00 | MYR 11.00 |
| Seri Kembangan | Selangor / Klang Valley | 27 | 4.97% | MYR 22.00 | MYR 7.67 |
| Puchong | Selangor / Klang Valley | 24 | 4.42% | MYR 20.00 | MYR 7.33 |
| Tropicana | Selangor / Klang Valley | 24 | 4.42% | MYR 21.00 | MYR 10.50 |
| Ampang Selangor | Selangor / Klang Valley | 21 | 3.87% | MYR 39.88 | MYR 17.50 |

**Top Venues:**

| Venue | Sub-Area | Region | Meets | Share (%) | Median MYR/sess | Median MYR/hr |
|---|---|---|---:|---:|---:|---:|
| Tomaz Pickleball Club | USJ | Selangor / Klang Valley | 29 | 5.34% | MYR 27.00 | MYR 8.50 |
| Apex Pickleball | Ampang Selangor | Selangor / Klang Valley | 20 | 3.68% | MYR 44.94 | MYR 21.25 |
| P3 Courts | Kuchai Lama | KL City | 19 | 3.50% | MYR 33.00 | MYR 11.00 |
| The Hood | Chow Kit | KL City | 19 | 3.50% | MYR 25.00 | MYR 10.00 |
| Grand Rally Pickleball Shah Alam | Shah Alam | Selangor / Klang Valley | 17 | 3.13% | MYR 20.00 | MYR 7.50 |
| Pickle Pop Club @ Bukit Jalil | Bukit Jalil | KL City | 17 | 3.13% | MYR 19.00 | MYR 6.33 |
| The Backyard Pickleball | Petaling Jaya | Selangor / Klang Valley | 14 | 2.58% | MYR 20.00 | MYR 6.83 |
| Pickle Wave | Puchong | Selangor / Klang Valley | 13 | 2.39% | MYR 19.00 | MYR 6.67 |
| The Pickle Vibe @ Kepong | Kepong | KL City | 13 | 2.39% | MYR 65.00 | MYR 32.50 |
| Alpha Genz Club ( Pickleball Sports Centre ) | Cheras KL | KL City | 12 | 2.21% | MYR 15.00 | MYR 5.00 |

## 5. Benchmark Pool Analytics (Upcoming > Dec 20 + Recent/Ended KL Meets)

### Pricing Summary (MYR/session & MYR/hour)

| Segment | Meets | Priced | Median | Mean | P25–P75 | Min–Max |
|---|---:|---:|---:|---:|---:|---:|
| **Overall — MYR / Session** | 479 | 465 | MYR 25.00 | MYR 33.26 | MYR 18.00–MYR 33.00 | MYR 1.00–MYR 230.00 |
| KL City — MYR / Session | 124 | 120 | MYR 28.00 | MYR 40.02 | MYR 20.00–MYR 40.00 | MYR 5.00–MYR 220.00 |
| Selangor / KV — MYR / Session | 355 | 345 | MYR 25.00 | MYR 30.91 | MYR 18.00–MYR 30.00 | MYR 1.00–MYR 230.00 |
| **Overall — MYR / Hour** | 479 | 465 | MYR 9.67 | MYR 15.02 | MYR 7.00–MYR 12.50 | MYR 0.50–MYR 185.00 |
| KL City — MYR / Hour | 124 | 120 | MYR 11.00 | MYR 18.01 | MYR 7.33–MYR 14.00 | MYR 2.50–MYR 130.00 |
| Selangor / KV — MYR / Hour | 355 | 345 | MYR 9.00 | MYR 13.98 | MYR 6.67–MYR 12.00 | MYR 0.50–MYR 185.00 |

- **Session Duration**: 479/479 meets with parsed duration — Median `3.00 hrs`, Mean `2.61 hrs` (Range `1.00–6.00 hrs`).
- **Excluding 1-to-1 / Private Coaching (`n = 445` open-play / group meets)**: Median `MYR 25.00/sess` (Mean `MYR 30.35`), Median `MYR 9.41/hr` (Mean `MYR 12.87/hr`).

### Price Band Distributions

**MYR / Session Bands** (n = 465 priced, 14 unpriced):

| Band (MYR/session) | Count | Share (%) |
|---|---:|---:|
| <20 | 135 | 29.03% |
| 20-24 | 85 | 18.28% |
| 25-29 | 91 | 19.57% |
| 30-34 | 41 | 8.82% |
| 35-39 | 35 | 7.53% |
| 40+ | 78 | 16.77% |

**MYR / Hour Bands** (n = 465 priced, 14 unpriced):

| Band (MYR/hr) | Count | Share (%) |
|---|---:|---:|
| <8 | 156 | 33.55% |
| 8-10 | 80 | 17.20% |
| 10-12 | 90 | 19.35% |
| 12-15 | 62 | 13.33% |
| 15+ | 77 | 16.56% |

### DUPR / Skill Tier Distribution

| Skill Bucket | Count | Share (%) | Priced | Median MYR/sess | Mean MYR/sess | Median MYR/hr | Mean MYR/hr |
|---|---:|---:|---:|---:|---:|---:|---:|
| Open / All Levels / Unspecified | 270 | 56.37% | 257 | MYR 23.00 | MYR 36.19 | MYR 9.00 | MYR 17.14 |
| Beginner (<2.5) | 55 | 11.48% | 54 | MYR 20.00 | MYR 23.50 | MYR 9.00 | MYR 10.47 |
| Low Intermediate (2.5–2.99) | 104 | 21.71% | 104 | MYR 29.00 | MYR 31.59 | MYR 10.00 | MYR 12.59 |
| Intermediate (3.0–3.49) | 41 | 8.56% | 41 | MYR 27.00 | MYR 33.49 | MYR 11.00 | MYR 15.21 |
| Advanced (3.5+) | 9 | 1.88% | 9 | MYR 24.00 | MYR 26.56 | MYR 8.33 | MYR 8.97 |

### Time & Format Splits

| Dimension / Segment | Count | Share (%) | Median MYR/sess | Mean MYR/sess | Median MYR/hr | Mean MYR/hr |
|---|---:|---:|---:|---:|---:|---:|
| Day: Weekday | 443 | 92.48% | MYR 25.00 | MYR 33.74 | MYR 10.00 | MYR 15.28 |
| Day: Weekend | 36 | 7.52% | MYR 18.00 | MYR 27.37 | MYR 8.75 | MYR 11.76 |
| Window: Peak (After 6pm / Weekend) | 299 | 62.42% | MYR 25.00 | MYR 30.87 | MYR 10.00 | MYR 12.53 |
| Window: Off-Peak (Weekday <6pm) | 180 | 37.58% | MYR 20.00 | MYR 37.41 | MYR 7.50 | MYR 19.34 |
| Format: Social | 348 | 72.65% | MYR 22.00 | MYR 29.51 | MYR 9.00 | MYR 12.77 |
| Format: King Court | 45 | 9.39% | MYR 28.00 | MYR 29.36 | MYR 10.00 | MYR 10.00 |
| Format: DUPR-Rated | 52 | 10.86% | MYR 30.00 | MYR 36.63 | MYR 12.75 | MYR 16.05 |
| Format: Coaching / Drill | 34 | 7.10% | MYR 80.00 | MYR 74.03 | MYR 40.00 | MYR 45.03 |

*Format tag mentions (non-exclusive)*: Social `406`, King Court `45`, DUPR-Rated `60`, Coaching/Drill `95`, Ladder `45`, Competitive/Challenge `81`.

### Geography & Venue Concentration

**Top Sub-Areas:**

| Sub-Area | Region | Meets | Share (%) | Median MYR/sess | Median MYR/hr |
|---|---|---:|---:|---:|---:|
| Petaling Jaya | Selangor / Klang Valley | 72 | 15.03% | MYR 27.50 | MYR 11.67 |
| USJ | Selangor / Klang Valley | 50 | 10.44% | MYR 26.00 | MYR 9.00 |
| Shah Alam | Selangor / Klang Valley | 35 | 7.31% | MYR 20.00 | MYR 9.50 |
| Subang Jaya | Selangor / Klang Valley | 32 | 6.68% | MYR 25.00 | MYR 8.33 |
| Seri Kembangan | Selangor / Klang Valley | 31 | 6.47% | MYR 25.00 | MYR 8.33 |
| Klang | Selangor / Klang Valley | 24 | 5.01% | MYR 22.00 | MYR 9.00 |
| Kuchai Lama | KL City | 24 | 5.01% | MYR 33.00 | MYR 11.00 |
| Puchong | Selangor / Klang Valley | 24 | 5.01% | MYR 22.50 | MYR 6.83 |
| Kuala Lumpur | KL City | 22 | 4.59% | MYR 35.00 | MYR 11.84 |
| Dutamas / Solaris | KL City | 21 | 4.38% | MYR 18.00 | MYR 4.50 |

**Top Venues:**

| Venue | Sub-Area | Region | Meets | Share (%) | Median MYR/sess | Median MYR/hr |
|---|---|---|---:|---:|---:|---:|
| Tomaz Pickleball Club | USJ | Selangor / Klang Valley | 38 | 7.93% | MYR 26.50 | MYR 9.00 |
| Picklestop | Dutamas / Solaris | KL City | 21 | 4.38% | MYR 18.00 | MYR 4.50 |
| P3 Courts | Kuchai Lama | KL City | 17 | 3.55% | MYR 33.00 | MYR 11.00 |
| Pickle Wave | Puchong | Selangor / Klang Valley | 12 | 2.51% | MYR 25.50 | MYR 8.33 |
| Stadium Pickleball KWC | Pudu / Imbi | KL City | 12 | 2.51% | MYR 24.00 | MYR 10.00 |
| The Hood | Chow Kit | KL City | 12 | 2.51% | MYR 18.00 | MYR 9.00 |
| Pickle Pop Club @ Bukit Jalil | Bukit Jalil | KL City | 11 | 2.30% | MYR 28.00 | MYR 14.00 |
| Starling Pickl3 Town | Damansara Utama | Selangor / Klang Valley | 11 | 2.30% | MYR 28.00 | MYR 11.00 |
| Double Bounce Balakong (Dbb) | Seri Kembangan | Selangor / Klang Valley | 10 | 2.09% | MYR 20.00 | MYR 6.67 |
| Grand Rally Pickleball Shah Alam | Shah Alam | Selangor / Klang Valley | 10 | 2.09% | MYR 17.50 | MYR 7.50 |

### Benchmark Sub-Pool Breakdown (Upcoming vs. Recent/Ended)

| Sub-Pool | Meets | Priced (Sess) | Median MYR/sess | Mean MYR/sess | Median MYR/hr | Mean MYR/hr |
|---|---:|---:|---:|---:|---:|---:|
| Benchmark Upcoming (> Dec 20) | 478 | 464 | MYR 25.00 | MYR 33.27 | MYR 9.67 | MYR 15.03 |
| Benchmark Recent / Ended | 1 | 1 | MYR 28.00 | MYR 28.00 | MYR 9.33 | MYR 9.33 |

## 6. Supplementary Combined All-Collected Summary

*Note: This supplementary table combines Primary + Benchmark + Undated records strictly for aggregate reference; always rely on Sections 3–5 for window-separated analysis.*

| Segment | Meets | Priced | Median | Mean | P25–P75 | Min–Max |
|---|---:|---:|---:|---:|---:|---:|
| All Collected — MYR / Session | 1022 | 995 | MYR 25.00 | MYR 34.48 | MYR 18.00–MYR 33.00 | MYR 1.00–MYR 500.00 |
| All Collected — MYR / Hour | 1022 | 995 | MYR 9.33 | MYR 16.68 | MYR 6.67–MYR 12.50 | MYR 0.50–MYR 250.00 |
