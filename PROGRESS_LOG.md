# Marcus Pickleball Biomechanics & Physics Progress Log

This file tracks every video analysis session, biomechanical KPI, friend/peer feedback filter, and on-court calibration milestone for **Marcus** (**Selkirk Boomstik Elongated + 3g at 4/8 Throat**, **Colin Johns Low-Entropy Wall Template**).

---

## Session 1 Baseline & Deep Dive (Oct 14 – Oct 17, 2026)

- **Video Dataset**: `/Users/marcus/Downloads/pickleball 20261014 2` (93 `.MOV` clips, `704.7s` total rally time across 5 full matches, `1080x1920 @ 60fps`).
- **Full 12-Plate Telestrator Report**: [`sessions/2026-10-14_match_analysis.md`](./sessions/2026-10-14_match_analysis.md)

### 1. Positive Benchmarks to Lock In (已建立的核心标杆)
| Benchmark | Video Reference | Diagnostic Plate | Physics & Biomechanical Mechanism |
| :--- | :--- | :--- | :--- |
| **Elongated Peak-Contact Linear Push** | `IMG_1199.MOV @ 5.0s` | [`plate5_positive_benchmarks.jpg`](./assets/plates/plate5_positive_benchmarks.jpg) | Full extension utilizing the Boomstik Elongated's lever arm to drive downward into the middle corridor without wrist flick. |
| **Deep Squat COM & Kitchen Firm Push** | `IMG_1200.MOV @ 4.3s` | [`plate5_positive_benchmarks.jpg`](./assets/plates/plate5_positive_benchmarks.jpg) | Knee flexion $\approx 105^\circ$, eye-level brought down to `95cm` (near net cord `86–91cm`), compact 30cm front contact anchor. |
| **Parallax-Free Out-Ball Dodge** | `IMG_1218.MOV @ 6.53s` | [`plate11_left_side_dinking_and_dodge_1218.jpg`](./assets/plates/plate11_left_side_dinking_and_dodge_1218.jpg) | Low COM eliminated overhead parallax error, allowing immediate recognition of a chest-high drive sailing out of bounds. |
| **Backhand Chest Shield Setup** | `IMG_1214.MOV @ 4.7s` | [`plate9_backhand_transition_reset_1214.jpg`](./assets/plates/plate9_backhand_transition_reset_1214.jpg) | Fast 4/8 throat-weighted hand speed sets a compact backhand shield 30cm in front of the sternum. |
| **Wide Split-Step & 15° Inward Chest Vector** | `IMG_1171.MOV @ 2.0s`, `IMG_1236.MOV @ 2.0s` | [`plate12_frontal_view_chest_vector_1171_1236.jpg`](./assets/plates/plate12_frontal_view_chest_vector_1171_1236.jpg) | Symmetrical wide base on return and 15° inward torso orientation ($\vec{n}$) sealing the doubles middle corridor. |

---

### 2. Core Root-Cause Vulnerabilities Identified (待修正的核心物理痛点)

| Priority Tier | Vulnerability | Video Evidence | Diagnostic Plate | Root-Cause Physics & Actionable Fix |
| :--- | :--- | :--- | :--- | :--- |
| **Tier 1 (COM & Parallax)** | Standing upright (`COM` too high, eye-level `45–55cm` above net cord) | `IMG_1189.MOV @ 5.8s`, `IMG_1196.MOV @ 2.0s` | [`plate1_tier1_com_parallax.jpg`](./assets/plates/plate1_tier1_com_parallax.jpg) | High eye level creates overhead Parallax Error and forces downward arm reaching. **Fix**: Flex knees (`110°–120°`) to bring eye level down toward `91cm`. |
| **Tier 1/2 (Momentum Decoupling)** | Hitting while running forward without a Split-Step brake | `IMG_1208.MOV @ 1.65s–2.10s` | [`plate2_tier1_2_moving_contact_1208.jpg`](./assets/plates/plate2_tier1_2_moving_contact_1208.jpg) | Forward body velocity $\vec{v}_{\text{body}}$ adds to paddle velocity $\vec{v}_{\text{paddle}}$, launching balls long/high. **Fix**: Mandatory Split-Step brake `0.2s` before contact ($\vec{v}_{\text{body}} \to 0$). |
| **Tier 2 (Paddle Clock Angle & Wrist Lock)** | **"Paddle Tip Pointing Up (`拍头向上` 11–12 o'clock)" on waist/low forehand pushes** | `IMG_1195.MOV @ 3.3s & 4.2s`, `IMG_1189.MOV @ 9.7s`, `IMG_1208.MOV @ 2.10s` | [`plate4_tier3_air_window_1195.jpg`](./assets/plates/plate4_tier3_air_window_1195.jpg), [`plate3_tier2_rigid_triangle_1189.jpg`](./assets/plates/plate3_tier2_rigid_triangle_1189.jpg) | Holding the paddle vertical (12 o'clock) on a waist-high ball (`80cm`) puts the sweet spot at chest height (`95cm`), causing dead-zone throat hits, Chicken Wing elbow, and upward wrist flick ($\omega_{\text{wrist}} > 0$). **Fix**: Apply the **Paddle Clock Rule** (`8:30–9 o'clock` horizontal on waist balls; `7–8 o'clock` angled down on below-net balls; NEVER flick tip up to 12 o'clock on follow-through). |
| **Tier 2/3 (Mid-Court Drop Mechanics)** | 6 o'clock wrist pendulum scoop + standing up `15cm+` during contact | `IMG_1204.MOV @ 3.5s–4.1s` | [`plate8_drop_pendulum_vs_linear_1204.jpg`](./assets/plates/plate8_drop_pendulum_vs_linear_1204.jpg) | Upward torso velocity ($v_{z,\text{body}} > 0$) + upward wrist scoop pops the ball up. **Fix**: Keep head level constant ($\Delta z_{\text{head}} = 0$) and push linearly from the shoulder. |
| **Tier 2/4 (Transition Backhand Reset)** | Swinging right arm outward after setting backhand chest shield | `IMG_1214.MOV @ 5.0s & 7.0s` | [`plate9_backhand_transition_reset_1214.jpg`](./assets/plates/plate9_backhand_transition_reset_1214.jpg) | Active arm swing in transition adds impulse and off-center torque. **Fix**: Stop the paddle 30cm in front of sternum with `1/10` soft grip (**Inelastic Kinetic Wall**). |
| **Protocol 1 (Overhead Balance)** | Reaching overhead with upper body tilt instead of footwork ("Flamingo" single-leg collapse) | `IMG_1194.MOV @ 1.6s–2.4s` | [`plate7_overhead_balance_collapse_1194.jpg`](./assets/plates/plate7_overhead_balance_collapse_1194.jpg) | Conservation of angular momentum ($\vec{L} = I\vec{\omega}$) forces left leg to kick up when torso tilts left. **Fix**: Drop-step behind the ball first; if off-balance, hit a `70%` controlled placement push. |
| **Protocol 2 (High-Pace Defense)** | `2.8m` middle gap with partner + passive low paddle (`6 o'clock`) vs banger | `IMG_1203.MOV @ 1.5s & 1.8s` | [`plate10_high_pace_defense_middle_gap_1203.jpg`](./assets/plates/plate10_high_pace_defense_middle_gap_1203.jpg) | `60cm` vertical travel from knee to chest takes `>250ms`, losing to fast drives. **Fix**: Keep `1.8m–2.1m` partner spacing and pre-set paddle at `85cm` chest height when opponent winds up. |
| **Protocol 3 (Emergency Rush Recovery)** | Bending waist `90°` + swinging vertically behind knee when rushing net | `IMG_1197.MOV @ 2.8s–4.2s` | [`plate6_emergency_rush_recovery_1197.jpg`](./assets/plates/plate6_emergency_rush_recovery_1197.jpg) | Forward momentum + vertical chop hits net or pops up. **Fix**: Drop rear knee, `1/10` grip, lock wrist at **60° open face Slanted Slide (滑铲轻垫)**. |

---

### 3. Peer Advice Filter Log (球友建议物理甄别记录)

#### Date: Oct 17, 2026 — Dinner Discussion with Pickleball Friends
- **What Friends Said**:
  1. *"Your pushing (`推`) method is incorrect."*
  2. *"Your paddle head is pointing UP (`拍头向上`)."*
- **Coach's Physics Verdict**:
  1. **Keep the Linear Push Strategy (100% Correct)**: Never abandon the Colin Johns low-entropy linear push for big tennis/badminton swings or wrist-whip topspin. However, upgrade from **"Arm-Only Poke"** (`IMG_1189`) to **"Chest-Driven Linear Push"** (`IMG_1199` / `IMG_1200`), where the knees and core drive a locked rigid triangle forward 20cm.
  2. **Fix the "Paddle Tip Up (`拍头向上`)" Bug on Waist/Low Balls (Friends Spotted a Real Flaw!)**:
     - Friends accurately noticed `IMG_1195 @ 3.3s & 4.2s`, `IMG_1189 @ 9.7s`, and `IMG_1208 @ 2.10s`, where Marcus held the paddle tip vertically at **11–12 o'clock** while hitting waist/low forehands, or flicked the tip up to 12 o'clock on follow-through.
     - **Actionable Rule Adopted**: **The Paddle Clock Rule (`拍头时钟法则`)** —
       - **10–11 o'clock (拍头微立)**: Chest/shoulder volleys & ready shield ONLY.
       - **8:30–9 o'clock (拍头放平)**: Waist/net-height forehand linear pushes.
       - **7–8 o'clock (拍头斜向下，锁死手腕)**: Below-net drops, resets, and dinks; finish with tip still at 8–9 o'clock (zero upward wrist flick).

---

## Session 2 Progress Audit & 3-Game Match Review (Dec 19, 2026)

- **Video Datasets (all `56` portable rally `.mp4` clips live in [`./assets/rallies_20261219/`](./assets/rallies_20261219/), `55.7 MB` total; raw full `1080p60` `.MOV` files archived locally outside Git)**:
  - **Game 1**: `IMG_2407` (`237.9s`, `23` rallies, side switch `110.12s`, `g1_r01.mp4` to `g1_r23.mp4`) vs **Franklin** (brown shirt w/ white logo) & **Black-Shirt** (black shirt, small white text).
  - **Game 2**: `IMG_2409` (`181.3s`, `17` segments / `15` resolved, side switch `090.11s`, `g2_r01.mp4` to `g2_r17.mp4`) vs **B&W** (black shirt, white shorts, red/black paddle) & **Tank** (black tank top, tan backwards cap, right wristband, high-elbow backhand chop serve).
  - **Game 3**: `IMG_2410` (`134.4s`, `16` rallies / `15` resolved, side switch `068.23s`, `g3_r01.mp4` to `g3_r16.mp4`) vs **Vincent** (royal-blue "VINCENT" shirt) & **Light-Blue** (light-blue shirt, right-arm sleeve, right-knee brace).
- **Partner (Open-Play / Occasional)**: All-black outfit, cream/light cap across all three games.
- **Full 12-Plate Telestrator Report**: [`sessions/2026-12-19_match_analysis.md`](./sessions/2026-12-19_match_analysis.md)
- **Illustrated Master Playbook (Tactics, Biomechanics, Drills & 4-Week Roadmap)**: [`sessions/2026-12-19_colin_johns_master_playbook.md`](./sessions/2026-12-19_colin_johns_master_playbook.md)
- **Verified Cross-Game Scoreboard (`56` segments, `53` decisive/resolved; `2` truncated G2: R2, R10; `1` off-frame G3: R6)**:
  - **Team M Wins**: `17 / 53 (32.1%)` (`6` G1 + `4` G2 + `7` G3).
  - **Team M Losses**: `36 / 53 (67.9%)` (`17` G1 + `11` G2 + `8` G3).
  - **Loss Breakdown (`12 + 4 + 15 + 3 + 2 = 36`)**: Marcus UEs `12 (33.3%)` [G1: `7` (`2N/3O/2P`), G2: `2` (`1N/0O/0P/1R`), G3: `3` (`0N/0O/2P/1T`)]; Marcus Forced `4 (11.1%)`; Partner UEs/Decisions `15 (41.7%)` [`14` verified + `1` likely G2 R16]; Middle/Spacing/Ambiguous `3 (8.3%)` [G1 R7 ambig., G2 R3 ambig., G3 R11 verified spacing leak]; Clean Opponent Winners `2 (5.6%)` [both G1: R16, R17; zero in G2 and G3].
  - **Signature Trend**: Marcus out-ball UEs dropped **`3 -> 0 -> 0`** across Games 1, 2, and 3.

### 1. Oct 17 Checklist Audit & Verified Gains
| Oct 17 Goal / Carryover | Grade | Video Reference | Diagnostic Plate | Verified Outcome |
| :--- | :---: | :--- | :--- | :--- |
| **Goal 1: Paddle Clock Rule** (`7–9` low/waist, zero `12` flick) | **B (Partial Pass)** | G1 R6 `074.79–074.91s`, G2 R10 `087.78–087.91s`, G3 R1 `004.8–006.9s`, G3 R6 `048.85s` | [`plate01_progress_paddle_clock_level_head_g1_g2.jpg`](./assets/plates_20261219/plate01_progress_paddle_clock_level_head_g1_g2.jpg), [`plate03_progress_split_step_frontal_g3.jpg`](./assets/plates_20261219/plate03_progress_split_step_frontal_g3.jpg) | Fixed on controlled kitchen/mid-court drops; old `12:00` reflex still leaks under sprint/transition pressure (G2 R7, G3 R15). |
| **Goal 2: Split-Step Brake** (`v_body = 0`) | **A- (Strong Pass)** | G1 R6 `074.41s`, G2 R1 `005.90s`, G3 R10 `072.10s`, G3 R15 `126.75s`, G3 R16 `132.60s` | [`plate03_progress_split_step_frontal_g3.jpg`](./assets/plates_20261219/plate03_progress_split_step_frontal_g3.jpg), [`plate08_g2_r1_lunge_vs_waist_hinge.jpg`](./assets/plates_20261219/plate08_g2_r1_lunge_vs_waist_hinge.jpg) | Automatic on routine approaches; missed only on wide lateral sprints (G1 R6 `076.0s`) and running returns (G1 R4, G2 R9). |
| **Goal 3: Constant Head Height on Drops** (`Δz_head = 0`) | **B+ (Strong in G2)** | G1 R6 `074.41–074.91s`, G2 R10 `087.52–088.17s` | [`plate01_progress_paddle_clock_level_head_g1_g2.jpg`](./assets/plates_20261219/plate01_progress_paddle_clock_level_head_g1_g2.jpg) | Eliminated Oct 14 `IMG_1204` stand-up flaw in G2 R10; relapsed once under pressure in G1 R3 (`+15–20cm`). |
| **80/20 Out-Ball Discipline** | **A (Signature Win)** | G1 R9 `096.55–096.95s`, G3 R10 `084.45–085.50s`, G3 R13 `107.24–107.72s` | [`plate02_progress_out_ball_dodge_g1_g3.jpg`](./assets/plates_20261219/plate02_progress_out_ball_dodge_g1_g3.jpg) | Clean no-swing reads across three separate lobs/drives; Marcus out errors fell `3 -> 0 -> 0`. |

### 2. Remaining Leaks & Equipment Physics Notes (Dec 19)
| Priority Tier | Remaining Leak | Video Evidence | Diagnostic Plate | Fix / Physics Cause |
| :--- | :--- | :--- | :--- | :--- |
| **Tier 2/3 (Pop-Ups)** | Open-face scoop + rising head (`+15–20cm`) & mid-court pop-ups fed to overhead hunters | G1 R3 `028.55–029.70s`, G1 R23 `234.88s`, G3 R3 `027.35s`, G3 R7 `055.20s` | [`plate04_g1_r3_scoop_standup_popup.jpg`](./assets/plates_20261219/plate04_g1_r3_scoop_standup_popup.jpg), [`plate12_opponent_scouting_all_3_games.jpg`](./assets/plates_20261219/plate12_opponent_scouting_all_3_games.jpg) | Keep knees loaded through finish, tip at `7:30–8:00`, low `3D Air Window`. |
| **Protocol 1 (Chest Floater)** | Downward backhand chop on chest-high floater into net | G1 R4 `043.45–043.85s` | [`plate05_g1_r4_chest_high_chop_net.jpg`](./assets/plates_20261219/plate05_g1_r4_chest_high_chop_net.jpg) | Replace downward slash with `70%` rigid-triangle linear push to middle corridor. |
| **Boomstik 4/8 MOI Limit** | Planted feet + wide reach outside shoulder twists paddle face into net | G1 R8 `085.95–086.45s` | [`plate06_g1_r8_boomstik_moi_reach_twist.jpg`](./assets/plates_20261219/plate06_g1_r8_boomstik_moi_reach_twist.jpg) | Keep `3g` throat lead for fast hand speed; shuffle-step so contact stays at `30cm` sternum anchor. |
| **Tier 2 (Transition Regression)** | Late vertical `11:30–12:00` takeback / `7:00 → 12:00` whip + upright baseline read miss | G2 R7 `064.10–064.60s`, G3 R15 `119.95–120.25s` | [`plate07_g2_r7_vertical_takeback_read_miss.jpg`](./assets/plates_20261219/plate07_g2_r7_vertical_takeback_read_miss.jpg), [`plate10_g3_r15_clock_regression_and_pivot.jpg`](./assets/plates_20261219/plate10_g3_r15_clock_regression_and_pivot.jpg) | Hold `8:30–9:00` shield early even when rushed deep or transitioning. |
| **Protocol 2 (Body Drive & Gap)** | Sideways hip pivot whiff on body drive; `>3m` lateral gap / `6:00` idle paddle when partner splits wide | G3 R15 `126.75–127.35s`, G2 R4 `032.40s`, G3 R11 `092.80–094.15s` | [`plate10_g3_r15_clock_regression_and_pivot.jpg`](./assets/plates_20261219/plate10_g3_r15_clock_regression_and_pivot.jpg), [`plate11_doubles_middle_gap_and_partner_isolation.jpg`](./assets/plates_20261219/plate11_doubles_middle_gap_and_partner_isolation.jpg) | Stay chest-square at `85cm` shield; shade `60–90cm` left onto centerline whenever partner goes wide. |
| **Protocol 1 & 3 (Residuals)** | Repeat Flamingo left-leg kick-up overhead (`IMG_1194` echo) & `90°` waist hinge (`IMG_1197` echo) | G2 R5 `048.64–049.08s` (inset R9 `081.35s`), G2 R1 `010.00–010.20s` | [`plate09_g2_r5_flamingo_overhead_repeat.jpg`](./assets/plates_20261219/plate09_g2_r5_flamingo_overhead_repeat.jpg), [`plate08_g2_r1_lunge_vs_waist_hinge.jpg`](./assets/plates_20261219/plate08_g2_r1_lunge_vs_waist_hinge.jpg) | Drop-step behind high balls before hitting; drop rear knee (`60°` slide) on short kitchen bounces. |

- **Open-Play Partner Note**: Focus on universal doubles rules (no complex stacking): `1.8–2.1m` shading rope, proactive forehand middle ownership (`"MINE"`), calling `"PLAY"` on deep floaters, and low-entropy resets to set up the partner's strong NVZ angles while insulating cross-court dink nets and body speedups.

### 3. Follow-Up Coaching Q&A & Mechanics Breakthroughs (Dec 21–22, 2026)

1. **Getting to the Kitchen (进厨房机制)**: On receiving games, hit high, deep, and slow 2nd shots (`1.2–1.5m` apex) to buy `1.5–2s` for both players to reach the NVZ. On serving games, run a 2-step progression (`3rd + 5th` Drive & Drop) with Red/Yellow/Green Light footwork: **Red** (ball above chest / pop-up) = brake or step back half a step with `85cm` shield; **Yellow** (flat net-height reply) = Split-Step + `1/10` inelastic reset; **Green** (ball dropping below opponent's knees) = charge the NVZ line.
2. **G2 R1 @ 0:06 Lunge Audit ([`g2_r01.mp4`](./assets/rallies_20261219/g2_r01.mp4))**: Good emergency save (`75/100`) with low COM and front contact, but stride stretched past `1.3m` (`>45°` forward lean), right arm over-extended, and tip rose toward `10:30–11:00` (energy tax contributed to the `0:10` straight-knee waist hinge). **Fix**: add one small shuffle step, narrow base, keep elbow slightly bent, and freeze tip at `8:00–9:00`.
3. **2nd Shot Drive / Return Audit ([`g1_r01`](./assets/rallies_20261219/g1_r01.mp4), [`g1_r04`](./assets/rallies_20261219/g1_r04.mp4), [`g1_r09`](./assets/rallies_20261219/g1_r09.mp4), [`g2_r05`](./assets/rallies_20261219/g2_r05.mp4), [`g2_r06`](./assets/rallies_20261219/g2_r06.mp4), [`g2_r09`](./assets/rallies_20261219/g2_r09.mp4))**: Tactically solid (`80/100`, near-zero error depth), but front-facing without a `30°` shoulder turn, straight right-arm side sweep, and overly vertical `11:30–12:00` finish. **Fix**: start `1m` behind baseline, `30°` unit turn, `8:30–9:00` step-through `70%` linear push (`30–60cm` above net, `1.2–1.5m` apex).
4. **3rd Shot Drive Audit ([`g1_r10`](./assets/rallies_20261219/g1_r10.mp4), [`g3_r15`](./assets/rallies_20261219/g3_r15.mp4))**: Currently `55–60/100` (verified note: `G3 R10`, `R11`, `R16` were 2nd-shot returns since partner was already at NVZ). Main flaws: straight-arm `7:00` backswing, straightening knees with `12:00` vertical whip, and standing static at the baseline. **Fix**: cut backswing in half (`8:30–9:00`), stay low shifting weight forward, `70%` low drive (`15–25cm` over net), stop finish at left chest (`9:30–10:30`), then advance 2 steps + Split-Step for the 5th-shot Drop.
5. **Left-Hand Limiter for Forehand Over-Extension (左手限位法)**: Marcus's **two-handed backhand (2HBH / 双反)** never over-extends because both hands form a closed kinematic triangle. Port that lock to single-hand forehands, Resets, and shoulder-axis Pendulum Pushes: keep left hand lightly on throat during prep; on release, park left hand quietly in front of the left chest/ribs (never fling behind back or dangle at thigh); keep right elbow bent (`120–135°`, never locked straight `180°`); aim with the right shoe toe and belly button. Drill: **Towel-Under-Right-Armpit** + alternating `5x` 2HBH / `5x` FH sets. (Allow slight left-arm counterbalance only on extreme wide emergency lunges.)
6. **Fast-Hand Meta & Left-Side (Ad) Speed-Up Counter**: Zero-backswing `85cm` chest shield + Boomstik `4/8` throat weighting saves `~150ms` vs big swings. When playing Left (Ad) side against cross-court speed-ups from opponent's right targeting Marcus's right shoulder/hip (Chicken Wing): turn chest `15–20°` toward the hitter, bias backhand with Marcus's strong **2HBH `10–15cm` compact counter-punch**, squat/dodge high right-shoulder speed-ups for free out-ball points, and keep cross-court dinks wider away from the hitter's forehand strike zone.
7. **Why Kitchen Drops Go Too High (Drop 冒高 4 开关)**: (1) Straightening knees at contact (`+15–20cm` upward velocity), (2) fear of the net opening the paddle face `45–60°` plus upward wrist scoop, (3) tight grip (`>4/10`) activating Boomstik bounce or contacting on the rise, (4) trajectory apex aimed over the net instead of `30–50cm` in front of own net. **3-second fix**: exhale `1/10` -> glass ceiling -> close face `~10°` and pull apex back `30cm`.
8. **Active Current 3-Priority Focus (当前只专注 3 件事)**:
   - Focus 1: 打球不直腿、不翘 `12` 点、打完第三板进两步急停。
   - Focus 2: 防球胸对球、拍架 `85cm`、呼气吸慢不转髋（常规正手/Reset/Push 左手留胸前余光内、右肘不伸直）。
   - Focus 3: 双打搭档出边我补中、拍不垂 `6` 点、中路早喊 `MINE`。

---

## Oct 17 Checklist Result (Archived) & Next Session Checklist (Dec 19 -> Next Match)

- [~] **Oct 17 Goal 1 (Paddle Clock Angle)**: *Partial Pass (B)*: fixed on controlled kitchen/mid-court drops (`G1 R6`, `G2 R10`, `G3 R1/R6`), still relapses to `12:00` under baseline/transition pressure (`G2 R7`, `G3 R15`).
- [x] **Oct 17 Goal 2 (Split-Step Brake)**: *Strong Pass (A-)*: consistent on routine approaches (`G1 R6`, `G2 R1`, `G3 R10/R15/R16`), remaining misses only on full lateral sprints.
- [~] **Oct 17 Goal 3 (Constant Head Height on Drops)**: *Strong in G2 / Partial Overall (B+)*: locked flat in `G2 R10` and `G1 R6`, rose `+15–20cm` once under pressure in `G1 R3`.

### Active Next-Session 3-KPI Checklist
- [ ] **KPI 1 (Zero Pop-Ups & No `12:00` Transition Whip)**: Keep low/waist resets and transition forehands at `7:00–9:00 o'clock` with constant head height ($\Delta z_{\text{head}} = 0$). Target: `0` pop-ups smashed and `0` `12:00` transition finishes per game.
- [ ] **KPI 2 (`85cm` Chest Shield & `6:00` Idle Paddle Ban)**: Stay chest-square against incoming drives (no sideways pivot whiff, fixes `G3 R15 @ 127.23s`). Shade `60–90cm` left onto the centerline with paddle at `85cm` whenever partner pulls wide left (fixes `G2 R4`, `G3 R11`).
- [ ] **KPI 3 (Kill Residual Body Mechanics: Flamingo & Waist Hinge)**: Drop-step behind high balls with both feet planted (fixes `G2 R5 @ 048.86s`). Drop rear knee with a `60°` slanted slide on short kitchen bounces instead of `90°` straight-knee hip hinge (fixes `G2 R1 @ 010.0s`).
