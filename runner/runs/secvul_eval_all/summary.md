# SecVulEval unified matrix summary

## Detection (strict: invalid/truncated counted as error)
| arm | n | valid | accuracy | precision | recall | macro_F1 |
|---|---:|---:|---:|---:|---:|---:|
| deepseek-flash_off_context_off | 160 | 160 | 0.2313 | 0.7273 | 0.0625 | 0.2178 |
| deepseek-flash_off_context_on | 160 | 160 | 0.275 | 0.9286 | 0.1016 | 0.2657 |
| deepseek-pro_off_context_off | 160 | 159 | 0.225 | 0.8333 | 0.0391 | 0.204 |
| deepseek-pro_off_context_on | 160 | 159 | 0.2125 | 0.6667 | 0.0312 | 0.1911 |
| mimo-flash_off_context_off | 160 | 160 | 0.3375 | 0.8929 | 0.1953 | 0.3371 |
| mimo-flash_off_context_on | 160 | 160 | 0.325 | 0.7941 | 0.2109 | 0.3249 |
| minimax-m3.1-flash_default_context_off | 160 | 160 | 0.4188 | 0.8302 | 0.3438 | 0.4086 |
| minimax-m3.1-flash_default_context_on | 160 | 160 | 0.4313 | 0.8364 | 0.3594 | 0.4192 |
| qwen3-vl-4b_default_context_off | 160 | 160 | 0.225 | 1.0 | 0.0312 | 0.2005 |
| qwen3-vl-4b_default_context_on | 160 | 160 | 0.2437 | 1.0 | 0.0547 | 0.2248 |

## Repair strict reference match (all 200; test in parentheses)
| arm | n | pass | review | fail | no_sub | pass_rate | semantic_pass_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| deepseek-flash_off_context_off | 200 | 3 | 133 | 54 | 10 | 0.015 | 0.05 |
| deepseek-flash_off_context_on | 200 | 12 | 128 | 42 | 18 | 0.06 | 0.125 |
| deepseek-pro_off_context_off | 200 | 3 | 65 | 82 | 50 | 0.015 | 0.04 |
| deepseek-pro_off_context_on | 200 | 3 | 69 | 84 | 44 | 0.015 | 0.03 |
| mimo-flash_off_context_off | 200 | 2 | 153 | 20 | 25 | 0.01 | 0.03 |
| mimo-flash_off_context_on | 200 | 4 | 134 | 28 | 34 | 0.02 | 0.05 |
| minimax-m3.1-flash_default_context_off | 200 | 4 | 134 | 54 | 8 | 0.02 | 0.06 |
| minimax-m3.1-flash_default_context_on | 200 | 7 | 143 | 36 | 14 | 0.035 | 0.12 |
| qwen3-vl-4b_default_context_off | 121 | 0 | 32 | 57 | 32 | 0.0 | 0.0083 |
| qwen3-vl-4b_default_context_on | 121 | 1 | 28 | 49 | 43 | 0.0083 | 0.0083 |

## Token / allowance usage
| task | arm | recorded | prompt_tok | completion_tok | reasoning_tok | allowance | median_s |
|---|---|---:|---:|---:|---:|---:|---:|
| detection | deepseek-flash_off_context_off | 200 | 190520 | 1800 | 0 | 0.034596 | 2.15 |
| detection | deepseek-flash_off_context_on | 200 | 196737 | 1800 | 0 | 0.032712 | 2.16 |
| detection | deepseek-pro_off_context_off | 200 | 213624 | 1703 | 0 | 1.143447 | 2.8 |
| detection | deepseek-pro_off_context_on | 200 | 219841 | 1715 | 0 | 1.187926 | 2.65 |
| detection | mimo-flash_off_context_off | 200 | 176387 | 1600 | 0 | 0.024492 | 3.34 |
| detection | mimo-flash_off_context_on | 200 | 181865 | 1600 | 0 | 0.023969 | 3.15 |
| detection | minimax-m3.1-flash_default_context_off | 200 | 216815 | 117087 | 115124 | None | 5.73 |
| detection | minimax-m3.1-flash_default_context_on | 200 | 222537 | 104751 | 102798 | None | 5.26 |
| detection | qwen3-vl-4b_default_context_off | 200 | 176387 | 1600 | None | None | 2.76 |
| detection | qwen3-vl-4b_default_context_on | 200 | 181865 | 1600 | None | None | 2.76 |
| repair | deepseek-flash_off_context_off | 200 | 169952 | 26985 | 0 | 0.050021 | 2.96 |
| repair | deepseek-flash_off_context_on | 200 | 178007 | 34208 | 0 | 0.056377 | 3.08 |
| repair | deepseek-pro_off_context_off | 200 | 193152 | 22512 | 0 | 1.376433 | 3.73 |
| repair | deepseek-pro_off_context_on | 200 | 201207 | 23259 | 0 | 1.430796 | 3.74 |
| repair | mimo-flash_off_context_off | 200 | 157613 | 42723 | 0 | 0.033747 | 6.1 |
| repair | mimo-flash_off_context_on | 200 | 164709 | 37145 | 0 | 0.033126 | 5.65 |
| repair | minimax-m3.1-flash_default_context_off | 200 | 197510 | 307656 | 286668 | None | 8.44 |
| repair | minimax-m3.1-flash_default_context_on | 200 | 204916 | 291866 | 272221 | None | 8.41 |
| repair | qwen3-vl-4b_default_context_off | 121 | 89305 | 16327 | None | None | 17.7 |
| repair | qwen3-vl-4b_default_context_on | 121 | 93945 | 7709 | None | None | 19.14 |
