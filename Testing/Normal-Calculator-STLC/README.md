# Normal Calculator – STLC Documentation

**Repository:** `gouthamreddy3` – Normal Calculator  
**Testing lifecycle:** Software Testing Life Cycle (STLC)  
**Status:** Documentation prepared; test execution pending.

## Documentation index

1. [Test Strategy](Test-Plan/Test-Strategy.md)
2. [Test Plan](Test-Plan/Test-Plan.md)
3. [Functional Test Scenarios](Test-Cases/Functional-Test-Scenarios.md)
4. [Detailed Test Cases](Test-Cases/Detailed-Test-Cases.md)
5. [Test Execution Report](Test-Execution/Test-Execution-Report.md)
6. [Bug and Defect Report](Bug-Reports/Bug-Report.md)
7. [Retesting and Regression Testing Report](Regression-Testing/Retesting-Regression-Report.md)
8. [Test Execution Summary](Test-Reports/Test-Execution-Summary.md)
9. [Final Test Closure Report](Test-Reports/Test-Closure-Report.md)

## Important status note

All test cases are initially marked **Not Run**. Execute the application and record actual results before changing any status to Pass or Fail. Do not report zero defects until testing has been performed; the current defect status is **Not assessed**.

## Suggested STLC workflow

Requirement analysis → Test planning → Test case design → Test environment setup → Test execution → Defect reporting → Retesting and regression testing → Test closure.

## Execution

Open the Normal Calculator application using the project's documented run instructions. Execute each test case in `Test-Cases/Detailed-Test-Cases.md`, record the actual result and status, and update the reports in `Test-Execution`, `Bug-Reports`, `Regression-Testing`, and `Test-Reports`.

If a listed feature is not present in the current build, mark its test case **Blocked** or **Not Applicable** with a reason; do not treat it as passed.
