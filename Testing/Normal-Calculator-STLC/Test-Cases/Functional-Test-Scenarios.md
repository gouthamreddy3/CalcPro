# Functional Test Scenarios – Normal Calculator

## 1. Objective
Identify the user-facing calculator functions and the conditions that must be validated.

## 2. Functional Scenarios

| Scenario ID | Feature | Scenario |
|---|---|---|
| TS001 | Addition | Verify addition of two positive numbers. |
| TS002 | Subtraction | Verify subtraction of two positive numbers. |
| TS003 | Multiplication | Verify multiplication of two positive numbers. |
| TS004 | Division | Verify division when divisor is non-zero. |
| TS005 | Division by zero | Verify safe handling when divisor is zero. |
| TS006 | Decimal input | Verify calculations using decimal values. |
| TS007 | Zero input | Verify calculations where an operand is zero. |
| TS008 | Negative input | Verify negative-number calculations if supported by the UI. |
| TS009 | Clear | Verify that Clear resets the current calculation/display. |
| TS010 | Delete/backspace | Verify that Delete removes the last entered digit, if implemented. |
| TS011 | Percentage | Verify percentage calculation according to the specified product behaviour, if implemented. |
| TS012 | Equals | Verify that Equals evaluates the entered expression. |
| TS013 | Repeated operation | Verify consecutive calculations and operator changes. |
| TS014 | Invalid sequence | Verify handling of incomplete or consecutive operators. |
| TS015 | Large values | Verify display and calculation of large values. |
| TS016 | Result display | Verify that the result is readable and not unexpectedly truncated. |
| TS017 | Repeated equals | Verify behaviour when Equals is pressed more than once. |
| TS018 | UI controls | Verify buttons are visible, enabled and respond to user actions. |
| TS019 | Browser compatibility | Verify operation in supported browsers, for web builds. |
| TS020 | Responsiveness | Verify layout at supported desktop and smaller viewport sizes. |

## 3. Expected Outcome
Every implemented feature should behave according to the approved requirements. Invalid or unsupported input should be handled safely without crashing the application.

## 4. Notes
Scenarios involving percentage, negative input, keyboard input, repeated equals and chained calculations depend on the actual implementation and agreed requirements. Confirm their expected behaviour before execution.
