# Scientific Calculator - Detailed Test Cases

All test cases start with the status Not Run.

| ID | Test Scenario | Test Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| SC-TC-001 | Addition | 25 + 15 | 40 | Pending | Not Run |
| SC-TC-002 | Subtraction | 50 - 20 | 30 | Pending | Not Run |
| SC-TC-003 | Multiplication | 12 * 5 | 60 | Pending | Not Run |
| SC-TC-004 | Division | 100 / 4 | 25 | Pending | Not Run |
| SC-TC-005 | Division by zero | 10 / 0 | Safe error handling; no crash | Pending | Not Run |
| SC-TC-006 | Square | 8² | 64 | Pending | Not Run |
| SC-TC-007 | Square root | √81 | 9 | Pending | Not Run |
| SC-TC-008 | Square root of zero | √0 | 0 | Pending | Not Run |
| SC-TC-009 | Square root of negative number | √(-9) | Safe handling according to supported number domain | Pending | Not Run |
| SC-TC-010 | Power | 2^5 | 32 | Pending | Not Run |
| SC-TC-011 | Zero power | 5^0 | 1 | Pending | Not Run |
| SC-TC-012 | Sine | sin(30°) | 0.5 | Pending | Not Run |
| SC-TC-013 | Cosine | cos(60°) | 0.5 | Pending | Not Run |
| SC-TC-014 | Tangent | tan(45°) | Approximately 1 | Pending | Not Run |
| SC-TC-015 | Sine in radians | sin(π/2) | 1 | Pending | Not Run |
| SC-TC-016 | Natural logarithm | ln(1) | 0 | Pending | Not Run |
| SC-TC-017 | Common logarithm | log(100) | 2 | Pending | Not Run |
| SC-TC-018 | Logarithm of zero | log(0) | Safe error handling; no crash | Pending | Not Run |
| SC-TC-019 | Logarithm of negative number | log(-5) | Safe error handling; no crash | Pending | Not Run |
| SC-TC-020 | Factorial | 5! | 120 | Pending | Not Run |
| SC-TC-021 | Factorial of zero | 0! | 1 | Pending | Not Run |
| SC-TC-022 | Factorial of negative number | (-3)! | Safe rejection or defined domain error | Pending | Not Run |
| SC-TC-023 | Pi constant | π * 2 | Approximately 6.283185 | Pending | Not Run |
| SC-TC-024 | Parentheses | (5 + 3) * 2 | 16 | Pending | Not Run |
| SC-TC-025 | Operator precedence | 5 + 3 * 2 | 11 | Pending | Not Run |
| SC-TC-026 | Decimal calculation | 2.5 * 4 | 10 | Pending | Not Run |
| SC-TC-027 | Negative number | -8 + 3 | -5 | Pending | Not Run |
| SC-TC-028 | Nested parentheses | ((2 + 3) * 4) | 20 | Pending | Not Run |
| SC-TC-029 | Repeated clear | Clear an entered expression | Display is cleared | Pending | Not Run |
| SC-TC-030 | Invalid expression | 5 + * 2 | Safe validation or error message | Pending | Not Run |
| SC-TC-031 | Degree/radian conversion | sin(90°), sin(π/2) | Both approximately 1 in their respective modes | Pending | Not Run |
| SC-TC-032 | Inverse sine | asin(0.5) | 30° in degree mode | Pending | Not Run |
| SC-TC-033 | Inverse cosine | acos(0.5) | 60° in degree mode | Pending | Not Run |
| SC-TC-034 | Inverse tangent | atan(1) | 45° in degree mode | Pending | Not Run |
| SC-TC-035 | Euler constant | e^0 | 1 | Pending | Not Run |

Actual Result and Status must be updated after executing each test.
