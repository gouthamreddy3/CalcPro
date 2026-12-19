# Boundary Value Analysis – Normal Calculator

## Objective
To verify calculator behaviour at minimum, maximum and edge-case input values.

## Test Cases

| ID | Input | Expected Result |
|---|---|---|
| BVA001 | 0 + 0 | 0 |
| BVA002 | 0 + 10 | 10 |
| BVA003 | 0 - 10 | -10 |
| BVA004 | 0 × 100 | 0 |
| BVA005 | 10 ÷ 0 | Safe error handling |
| BVA006 | 0 ÷ 10 | 0 |
| BVA007 | 0.0001 + 0.0001 | 0.0002, within supported precision |
| BVA008 | 999999999 × 999999999 | Correct result or defined overflow handling |
| BVA009 | Maximum supported input length | Application handles input safely |
| BVA010 | Input exceeding supported length | Input rejected or handled safely |

## Execution
Record actual results, screenshots and Pass/Fail status after execution.

Note: Confirm the application's maximum input length and numeric precision before testing.
