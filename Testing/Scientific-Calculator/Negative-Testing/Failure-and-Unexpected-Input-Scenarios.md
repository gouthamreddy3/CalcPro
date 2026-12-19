# Failure and Unexpected Input Scenarios

## Application Failure Scenarios

| ID | Scenario | Expected Behaviour | Status |
|---|---|---|---|
| SC-FS-001 | Invalid expression submitted | Error handled safely | Not Run |
| SC-FS-002 | Division by zero | No application crash | Not Run |
| SC-FS-003 | Invalid mathematical domain | Safe error handling | Not Run |
| SC-FS-004 | Very large expression | Application remains stable | Not Run |
| SC-FS-005 | Very long input | Input is safely handled | Not Run |
| SC-FS-006 | Repeated calculation | Results remain consistent | Not Run |
| SC-FS-007 | Rapid button clicks | No unexpected application failure | Not Run |
| SC-FS-008 | Invalid keyboard input | Unsupported input is rejected | Not Run |
| SC-FS-009 | Unexpected empty expression | Safe validation | Not Run |
| SC-FS-010 | Calculation error followed by valid input | User can continue calculating | Not Run |

## Unexpected Input Scenarios

| ID | Input | Expected Behaviour | Status |
|---|---|---|---|
| SC-UI-001 | Spaces | Ignore or safely reject according to input rules | Not Run |
| SC-UI-002 | Letters | Reject unsupported characters | Not Run |
| SC-UI-003 | Symbols | Reject unsupported symbols | Not Run |
| SC-UI-004 | Multiple decimal points | Validate input | Not Run |
| SC-UI-005 | Multiple operators | Validate expression | Not Run |
| SC-UI-006 | Empty parentheses | Reject incomplete expression | Not Run |
| SC-UI-007 | Unbalanced parentheses | Show safe validation | Not Run |
| SC-UI-008 | Very long number | Safely limit or process input | Not Run |
| SC-UI-009 | Negative input | Process if supported | Not Run |
| SC-UI-010 | Decimal input | Calculate accurately within defined precision | Not Run |

## Recovery Scenarios

| ID | Scenario | Expected Behaviour | Status |
|---|---|---|---|
| SC-REC-001 | Enter valid input after invalid input | Calculation works | Not Run |
| SC-REC-002 | Clear after calculation error | Display resets | Not Run |
| SC-REC-003 | Perform a new calculation after an error | Application remains usable | Not Run |
| SC-REC-004 | Change angle mode | Selected mode is applied correctly | Not Run |
| SC-REC-005 | Reopen or restart application | Application starts normally | Not Run |
