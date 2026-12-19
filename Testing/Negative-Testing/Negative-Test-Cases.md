# Negative Testing – Normal Calculator

## Objective
To verify that invalid inputs and unexpected user actions do not crash the calculator or produce misleading results.

## Test Cases

| ID | Test Input / Action | Expected Result |
|---|---|---|
| NEG001 | Press equals without entering a number | Safely handled |
| NEG002 | Enter two decimal points in one number | Second decimal point rejected |
| NEG003 | Enter consecutive operators | Invalid sequence handled |
| NEG004 | Enter an incomplete expression | Safe validation |
| NEG005 | Divide a number by zero | Error handled without crash |
| NEG006 | Enter unsupported characters | Characters rejected |
| NEG007 | Press delete when display is empty | No crash |
| NEG008 | Press clear repeatedly | Display remains cleared |
| NEG009 | Enter a very long number | Input limit or safe handling |
| NEG010 | Press operators repeatedly | No unexpected application failure |

## Execution
Record actual behaviour and report confirmed defects in Bug-Report.md.
