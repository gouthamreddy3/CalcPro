# Detailed Test Cases – Normal Calculator

**Status convention:** Not Run, Pass, Fail, Blocked, Not Applicable.

| Test Case ID | Test Scenario | Preconditions | Test Steps | Test Input | Expected Result | Actual Result | Pass/Fail Status |
|---|---|---|---|---|---|---|---|
| TC001 | Addition | Calculator is open and ready. | Enter 10; select +; enter 20; select =. | 10 + 20 | Display shows 30. | Not Executed | Not Run |
| TC002 | Subtraction | Calculator is open and ready. | Enter 20; select −; enter 10; select =. | 20 − 10 | Display shows 10. | Not Executed | Not Run |
| TC003 | Multiplication | Calculator is open and ready. | Enter 5; select ×; enter 4; select =. | 5 × 4 | Display shows 20. | Not Executed | Not Run |
| TC004 | Division | Calculator is open and ready. | Enter 20; select ÷; enter 5; select =. | 20 ÷ 5 | Display shows 4. | Not Executed | Not Run |
| TC005 | Division by zero | Calculator is open and ready. | Enter 10; select ÷; enter 0; select =. | 10 ÷ 0 | Application handles the operation safely using the specified error message or result; no crash. | Not Executed | Not Run |
| TC006 | Decimal addition | Calculator is open and ready. | Enter 2.5 + 1.5 and select =. | 2.5 + 1.5 | Display shows 4 (or an equivalent accepted format). | Not Executed | Not Run |
| TC007 | Decimal multiplication | Calculator is open and ready. | Enter 1.2 × 2 and select =. | 1.2 × 2 | Display shows 2.4. | Not Executed | Not Run |
| TC008 | Zero operand | Calculator is open and ready. | Enter 0 + 8 and select =. | 0 + 8 | Display shows 8. | Not Executed | Not Run |
| TC009 | Clear button | A value or expression is displayed. | Press Clear/AC. | 123 | Display and current operation reset as specified. | Not Executed | Not Run |
| TC010 | Delete button | Delete/backspace control is available and 123 is entered. | Enter 123; press Delete once. | 123 | Last digit is removed; display shows 12. | Not Executed | Not Run |
| TC011 | Percentage | Percentage control is available and its behaviour is defined. | Enter a percentage example and activate %. | 200 and 10% | Result follows the application's documented percentage rule (for a simple 10% conversion, 20). | Not Executed | Not Run |
| TC012 | Equals control | A valid expression is entered. | Enter 7 + 3; press =. | 7 + 3 | Result 10 is displayed. | Not Executed | Not Run |
| TC013 | Incomplete expression | Calculator is open and ready. | Enter 8; select +; press = without a second operand. | 8 + | Application handles incomplete input safely according to requirements; no crash. | Not Executed | Not Run |
| TC014 | Consecutive operators | Calculator is open and ready. | Enter 8; select +; select ×; enter 2; press =. | 8 + × 2 | Invalid sequence is rejected or resolved according to defined input rules; no crash or misleading result. | Not Executed | Not Run |
| TC015 | Negative number | Negative input is supported by the UI. | Enter −5 + 2; press =. | −5 + 2 | Display shows −3. | Not Executed | Not Run |
| TC016 | Large number | Calculator is open and ready. | Enter 999999999 × 999999999; press =. | 999999999 × 999999999 | Correct result is calculated or a clear supported-range message is shown; UI remains usable. | Not Executed | Not Run |
| TC017 | Repeated equals | A valid expression has been evaluated once. | Enter 2 + 3; press = twice. | 2 + 3 | Repeated-equals behaviour matches the product requirement and remains stable. | Not Executed | Not Run |
| TC018 | Operator change | Calculator is open and ready. | Enter 9; select +; select −; enter 4; press =. | 9, +, −, 4 | Operator change is handled according to the defined input rules; no crash. | Not Executed | Not Run |
| TC019 | Clear after result | A calculation result is displayed. | Calculate 4 + 6; press Clear. | 4 + 6, then Clear | Display and stored calculation state reset as specified. | Not Executed | Not Run |
| TC020 | Button response | Calculator is open and ready. | Click each visible calculator control once. | Available UI controls | Each control responds and is not unexpectedly disabled or unresponsive. | Not Executed | Not Run |
| TC021 | Result readability | Calculator is open and ready. | Perform a calculation producing a multi-digit or decimal result. | 12345 ÷ 7 | Result is readable and not unintentionally clipped or overlapped. | Not Executed | Not Run |
| TC022 | Browser compatibility | Web application is accessible. | Open and test basic arithmetic in Chrome, Edge and Firefox. | 6 × 7 | Core calculation works consistently in each supported browser. | Not Executed | Not Run |
| TC023 | Responsive layout | Web application is accessible. | Resize viewport to desktop and smaller supported dimensions. | Viewport resize | Controls remain visible, usable and do not overlap. | Not Executed | Not Run |
| TC024 | Repeated calculation | Calculator is open and ready. | Calculate 3 + 2; then start and calculate 8 ÷ 2. | 3 + 2; 8 ÷ 2 | Second calculation is independent and displays 4. | Not Executed | Not Run |
| TC025 | Invalid character/input | Input mechanism allows text or keyboard entry. | Attempt an unsupported character or malformed input. | `abc` or unsupported symbol | Unsupported input is rejected or safely handled; application does not crash. | Not Executed | Not Run |

## Execution record
For every test, replace `Not Executed` with the observed result and update the status only after running the test. Attach screenshot or other evidence for failures.

## Status definitions
- **Not Run:** Test has not yet been executed.
- **Pass:** Actual result matches the approved expected result.
- **Fail:** Actual result differs from the approved expected result.
- **Blocked:** Test cannot be executed because of an environment, build or dependency issue.
- **Not Applicable:** Feature is not part of this application; provide a reason.
