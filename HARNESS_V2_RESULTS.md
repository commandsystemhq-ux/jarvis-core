# Jarvis Harness v2 Results (Multi-Plan + Brute-Force Differential + Minimal Counterexample) ⚔️
**Model:** `yousefnagy/Jarvis-27B` + `v0.8-DPO-Power` (zero new weight training!)

| Problem | Brute-Force Oracle | Best Wave-1 | After Minimal-Counterexample Repair | Time (s) |
|---|---|---|---|---|
| `abc400_c` | ⚠️ (0) | Plan_A_Math (tier=0/2) | ✅ PASS 40/40 | `434.4` |
| `3696` | ✅ (0) | Plan_A_Math (tier=2/2) | ❌ FAIL | `72.8` |

**System Solve Rate (C@3 × S on previously-failed HARD LCB v6):** **`1/2`** | Total Time: `8.5 min`