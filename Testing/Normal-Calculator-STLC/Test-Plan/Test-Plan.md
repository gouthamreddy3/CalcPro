# Test Plan – Normal Calculator

## 1. Project Details
- **Project:** Normal Calculator
- **Repository owner:** `gouthamreddy3`
- **Test level:** Unit, integration and system testing as supported by the project
- **Test approach:** Primarily manual

## 2. Testing Objective
Confirm that each supported calculator feature produces the expected result and that invalid operations are handled without crashes or misleading output.

## 3. Scope of Testing
Test the four basic arithmetic operations, decimal values, clear/delete controls, percentage if available, result display, invalid input and division by zero. Check layout and compatibility for the platforms supported by the application.

## 4. Test Method
1. Review requirements and identify expected behaviour.
2. Prepare test scenarios and detailed test cases.
3. Set up the application and record build/browser details.
4. Execute test cases with the specified inputs.
5. Compare actual and expected results.
6. Log defects with reproducible steps and evidence.
7. Retest fixes and run regression tests.
8. Prepare execution summary and closure recommendation.

## 5. Test Resources and Responsibilities
- **Tester:** Executes cases, records results and reports defects.
- **Developer:** Investigates and fixes confirmed defects.
- **Reviewer/Project owner:** Reviews unresolved issues and release recommendation.
- **Resources:** Application build, Windows computer, supported browser, test documents and GitHub repository.

## 6. Test Schedule
| Phase | Activity | Completion condition |
|---|---|---|
| 1 | Requirement analysis | Features and expected behaviour identified |
| 2 | Test planning | Strategy and plan reviewed |
| 3 | Test design | Scenarios and test cases prepared |
| 4 | Environment setup | Test build accessible |
| 5 | Test execution | Applicable cases executed and recorded |
| 6 | Defect management | Defects logged, fixed or dispositioned |
| 7 | Retesting/regression | Fixes and impacted features verified |
| 8 | Test closure | Final results and recommendation approved |

Dates and owners should be added when the actual testing schedule is agreed.

## 7. Test Data
| Data ID | Input | Purpose |
|---|---|---|
| TD01 | 10 + 20 | Basic addition |
| TD02 | 20 - 10 | Basic subtraction |
| TD03 | 5 × 4 | Basic multiplication |
| TD04 | 20 ÷ 5 | Basic division |
| TD05 | 10 ÷ 0 | Division-by-zero handling |
| TD06 | 2.5 + 1.5 | Decimal calculation |
| TD07 | 0 + 8 | Zero operand |
| TD08 | -5 + 2 | Negative value, if negative input is supported |
| TD09 | 12.5% | Percentage behaviour, if implemented |
| TD10 | 999999999 × 999999999 | Large-number/display handling |

## 8. Risks and Mitigation
- **Ambiguous percentage behaviour:** Confirm the product requirement before judging the result.
- **Precision differences:** Define acceptable display precision and rounding.
- **Feature not implemented:** Mark the case Not Applicable or Blocked with an explanation.
- **Environment issue:** Record browser/OS/build details and reproduce before logging an application defect.

## 9. Deliverables
All documents listed in the `Testing` folder README.
