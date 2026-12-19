# Scientific Calculator - Retesting and Regression Report

## Objective
Verify that fixed defects are resolved and that existing calculator features continue working after code changes.

## Retesting Scenarios
| ID | Scenario | Expected Result | Status |
|---|---|---|---|
| SC-REG-001 | Retest corrected calculation | Correct result | Not Run |
| SC-REG-002 | Retest scientific functions | Correct result | Not Run |
| SC-REG-003 | Retest division by zero handling | Safe error handling | Not Run |
| SC-REG-004 | Retest invalid expression handling | Safe validation | Not Run |
| SC-REG-005 | Retest degree/radian mode | Correct angle conversion | Not Run |
| SC-REG-006 | Retest parentheses | Correct expression evaluation | Not Run |
| SC-REG-007 | Retest factorial | Correct factorial result | Not Run |
| SC-REG-008 | Retest logarithms | Correct domain handling and result | Not Run |
| SC-REG-009 | Retest clear and delete | Correct input editing | Not Run |
| SC-REG-010 | Retest application stability | No unexpected crash | Not Run |

## Regression Execution
Record:
- Build or commit tested
- Defect IDs retested
- Test cases executed
- Passed and failed results
- Evidence
- Remaining issues

Regression testing must be performed after relevant fixes or changes.
