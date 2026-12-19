# Retesting and Regression Testing Report – Normal Calculator

## 1. Project Details
- Project: Normal Calculator
- Execution status: Pending
- Build/commit: To be recorded

## 2. Retesting
Retesting checks whether a previously reported defect has been fixed.

| Bug ID | Related Test Case | Previous Result | Fix Build/Commit | Retest Actual Result | Retest Status |
|---|---|---|---|---|---|
| To be added when a defect is reported | TCxxx | Fail | To be recorded | Not Executed | Pending |

If no defects are reported after execution, state that no retesting was required. Do not assume this before testing.

## 3. Regression Testing
Regression testing checks that existing features still work after a code change.

| Regression ID | Feature | Related Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| REG001 | Addition | TC001 | Correct sum displayed | Not Executed | Not Run |
| REG002 | Subtraction | TC002 | Correct difference displayed | Not Executed | Not Run |
| REG003 | Multiplication | TC003 | Correct product displayed | Not Executed | Not Run |
| REG004 | Division | TC004 | Correct quotient displayed | Not Executed | Not Run |
| REG005 | Clear/reset | TC009 | Calculator state resets | Not Executed | Not Run |
| REG006 | Decimal calculation | TC006 | Correct decimal result displayed | Not Executed | Not Run |
| REG007 | Division by zero | TC005 | Safe handling; no crash | Not Executed | Not Run |
| REG008 | Result display/UI | TC021 | Result remains readable | Not Executed | Not Run |

## 4. Retesting and Regression Procedure
1. Record the defect ID and fixed build/commit.
2. Repeat the original failed test using the same steps and data.
3. Record the retest result and evidence.
4. Run related regression cases to check for side effects.
5. Close the defect only if retesting passes.

## 5. Conclusion
Retesting and regression execution are pending. Update this report after fixes and relevant regression checks have been performed.
