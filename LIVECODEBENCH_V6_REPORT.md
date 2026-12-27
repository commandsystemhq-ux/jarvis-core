# LiveCodeBench v6 Official Evaluation — Jarvis v0.8-DPO-Power 🌍🏆
**Model:** `yousefnagy/Jarvis-27B` + `Jarvis-Code-LoRA v0.8-DPO-Power` | **Cost:** `$0.00`
**Dataset:** `livecodebench/code_generation_lite` (`test6.jsonl`, 12 stratified problems: 4 easy / 4 medium / 4 hard)
**Mode:** Direct code (`enable_thinking=False`, `max_new_tokens=1000`, Pass@1 strict, up to 40 tests/problem)

## Overall Pass@1: **`5/12` (41.7%)** | Time: `41.9 min`
- **Easy:** `4/4`
- **Medium:** `1/4`
- **Hard:** `0/4`

### Published Reference Context (full thinking mode on full release_v6):
- `Qwen3.8-27B` (raw, full thinking): `90.3%` | `Claude Opus 4.6 Max` (same card): `88.8%`

| # | Difficulty | Problem ID | Result | Time (s) | Details |
|---|---|---|---|---|---|
| 1 | easy | `abc400_b` | ✅ | 119.1 | passed 40/40 |
| 2 | easy | `abc399_b` | ✅ | 95.2 | passed 40/40 |
| 3 | easy | `3811` | ✅ | 31.5 | passed 33/33 |
| 4 | easy | `abc400_a` | ✅ | 18.8 | passed 40/40 |
| 5 | medium | `abc400_d` | ❌ | 200.2 | runtime@0/40: TypeError: 'str' object does not support item assignment |
| 6 | medium | `3677` | ❌ | 396.4 | fail@0/40: SyntaxError: invalid syntax |
| 7 | medium | `abc394_d` | ✅ | 290.6 | passed 40/40 |
| 8 | medium | `abc400_c` | ❌ | 394.7 | wrong_ans@0/40 |
| 9 | hard | `abc393_f` | ❌ | 283.9 | wrong_ans@0/40 |
| 10 | hard | `3696` | ❌ | 206.4 | fail@0/40: AssertionError: got=8 expected=11 |
| 11 | hard | `abc395_f` | ❌ | 398.3 | wrong_ans@0/40 |
| 12 | hard | `arc191_c` | ❌ | 54.8 | wrong_ans@0/2 |