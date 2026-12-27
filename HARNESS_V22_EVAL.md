# Jarvis Harness v2.2 Evaluation (LiveCodeBench v6 Medium & Hard) ⚔️🏆
**Model:** `yousefnagy/Jarvis-27B` + `v0.8-DPO-Power`

| Problem | Diff | BF Diff Cases | Stress | Best Wave-1 | Final Private (40 tests) | Time (s) |
|---|---|---|---|---|---|---|
| `3696` | hard | 0 | ✅ | Plan_A_DP_Optimal (`0/3`) | ❌ FAIL | `797.3` |
| `abc396_c` | medium | 12 | ✅ | Plan_B_Algorithmic (`3/3`) | ✅ PASS 40/40 | `517.4` |
| `arc192_e` | hard | 0 | ✅ | Plan_A_DP_Optimal (`0/3`) | ❌ FAIL | `1155.8` |
| `3762` | hard | 12 | ✅ | Plan_A_DP_Optimal (`0/3`) | ❌ FAIL | `1040.6` |

**System Solve Rate (`C@3 × S`):** **`1/4`** | Total Time: `58.6 min`