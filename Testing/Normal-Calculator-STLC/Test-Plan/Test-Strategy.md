# Test Strategy – Normal Calculator

## 1. Objective
The objective is to verify that the Normal Calculator performs supported arithmetic operations correctly, handles invalid inputs safely, and provides a clear and usable interface.

## 2. Testing Approach
- Manual testing using documented test cases.
- Unit testing for calculation and input-validation logic where automated unit tests are available.
- Defect-based retesting after fixes.
- Regression testing after code changes.
- Exploratory checks for unexpected input combinations.

## 3. Testing Types
- Functional testing
- Unit testing
- Integration testing
- System testing
- Regression testing
- UI/UX testing
- Browser compatibility testing
- Basic performance and responsiveness testing
- Boundary value analysis
- Negative testing
- User acceptance testing

Only apply a testing type where the application architecture and available build support it. For example, browser compatibility testing applies to a web calculator; it is not applicable to a desktop-only build.

## 4. Scope

### In scope
- Addition, subtraction, multiplication and division.
- Decimal number calculations.
- Percentage operation, if implemented.
- Clear/reset and delete/backspace controls, if implemented.
- Equals/result display.
- Division-by-zero handling.
- Input validation and repeated/invalid operation handling.
- Display formatting and basic UI behaviour.
- Supported browser or operating-system compatibility.

### Out of scope
- Scientific or graphing functions not included in the Normal Calculator.
- User accounts, cloud sync or data storage unless present in the product.
- Security penetration testing and load testing beyond basic checks.

## 5. Testing Environment
- Operating system: Windows 10/11 (record exact version during execution).
- Browser: Google Chrome (record version).
- Additional browsers: Microsoft Edge and Mozilla Firefox, if the application is web-based.
- Screen sizes: desktop and a smaller viewport, where responsive layout is supported.
- Build/version: record the tested commit ID or release version.

## 6. Tools
- Google Chrome DevTools
- Microsoft Edge / Mozilla Firefox
- Visual Studio Code
- Git and GitHub
- Project's existing unit-test framework, if configured
- Screenshots or screen recording for defect evidence

## 7. Entry Criteria
- A testable application build is available.
- Core requirements and expected calculator behaviour are understood.
- Test environment is ready.
- Test scenarios and test cases are reviewed.

## 8. Exit Criteria
- All applicable planned test cases have been executed.
- Critical and high-severity defects are fixed or formally accepted.
- Fixed defects have been retested.
- Regression testing has been completed.
- Results, known issues and release recommendation are documented.

## 9. Risks
- Expected behaviour for percentage or chained calculations may be unclear.
- Browser-specific rendering or keyboard behaviour may differ.
- Floating-point precision may cause unexpected displayed values.
- Invalid input sequences may cause incorrect results or application errors.
- Testing may be blocked by an unavailable build or environment.

## 10. Deliverables
Test plan, test scenarios, detailed test cases, execution report, defect report, retesting/regression report, execution summary and closure report.
