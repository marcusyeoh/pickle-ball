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

## Next Session Checklist (下次上场重点验收目标)

- [ ] **Goal 1 (Paddle Clock Angle)**: On all waist-to-knee forehand pushes and drops, bend knees and angle paddle tip to **7–9 o'clock** (zero vertical 12 o'clock tip on low balls; zero upward wrist flip at finish).
- [ ] **Goal 2 (Split-Step Brake)**: Full split-step stop `0.2s` before every transition shot (`v_body = 0`).
- [ ] **Goal 3 (Constant Head Height on Drops)**: Keep head height level ($\Delta z_{\text{head}} = 0$) through mid-court drops without standing up at contact.
