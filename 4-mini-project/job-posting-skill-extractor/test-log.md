# Test Log

Run at least 10 test inputs and record the actual result. Do not mark tests as passed until you have run them.

| # | Test case | Expected result | Actual result | Pass/Fail |
|---|---|---|---|
| 1 | Valid CSV with required columns | CSV loads and preview appears | | |
| 2 | Empty CSV | Clear validation error | | |
| 3 | CSV missing `description` | Missing-column message | | |
| 4 | CSV with fewer than 80 rows | Warning appears; testing can continue | | |
| 5 | Short description mentioning Python | Python extracted only if evidenced | | |
| 6 | Bullet-point job description | Skills extracted from bullets | | |
| 7 | Alias `JS` in description | Normalize to JavaScript and verify | | |
| 8 | Unsupported skill returned by model | Skill is dropped | | |
| 9 | Groq API unavailable/invalid key | Clear API error message | | |
| 10 | Invalid AI JSON | Clear error handling | | |

## Prompt improvement

- Prompt change made:
- Before-test result:
- After-test result:
- Did it help? Explain honestly:
