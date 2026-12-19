# Failure and Unexpected Input Testing
## Application: Normal Calculator

## 1. Objective

The objective is to identify application failures, unexpected user inputs,
invalid expressions and conditions that may affect calculator functionality.

The application must handle invalid operations safely without crashing,
freezing or displaying misleading results.

## 2. Testing Approach

- Negative Testing
- Boundary Value Analysis
- Exploratory Testing
- Error Handling Testing
- Input Validation Testing
- Recovery Testing

## 3. Application Failure Scenarios

| ID | Failure Scenario | Test Input / Action | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| FS001 | Division by zero | 10 / 0 | Safe error handling | Not Executed | Not Run |
| FS002 | Zero divided by zero | 0 / 0 | Handle undefined result safely | Not Executed | Not Run |
| FS003 | Extremely large number | 999999999999999999999 | Handle supported limits safely | Not Executed | Not Run |
| FS004 | Very small decimal | 0.00000001 | Preserve supported precision | Not Executed | Not Run |
| FS005 | Empty expression | Press equals without input | Handle empty input safely | Not Executed | Not Run |
| FS006 | Incomplete expression | 10 + | Prevent invalid evaluation | Not Executed | Not Run |
| FS007 | Repeated button clicks | Click equals repeatedly | Application remains responsive | Not Executed | Not Run |
| FS008 | Repeated clear operation | Press Clear multiple times | Display remains cleared | Not Executed | Not Run |
| FS009 | Delete on empty display | Press Delete | No unexpected error | Not Executed | Not Run |
| FS010 | Long expression | Enter many digits and operators | Application handles input safely | Not Executed | Not Run |
| FS011 | Result overflow | Multiply very large numbers | Safe result or clear error | Not Executed | Not Run |
| FS012 | Invalid expression | 5 + * 2 | Reject or safely handle expression | Not Executed | Not Run |
| FS013 | Rapid calculations | Perform many calculations continuously | Application remains stable | Not Executed | Not Run |
| FS014 | Browser refresh | Refresh during calculation, if web-based | Application reloads safely | Not Executed | Not Run |
| FS015 | Display overflow | Calculate a long result | Result remains readable | Not Executed | Not Run |

## 4. Unexpected Input Scenarios

| ID | Unexpected Input | Example | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| UI001 | Alphabetic characters | abc | Reject unsupported characters | Not Executed | Not Run |
| UI002 | Special characters | @#$ | Reject unsupported characters | Not Executed | Not Run |
| UI003 | Multiple decimal points | 2.5.6 | Reject invalid number | Not Executed | Not Run |
| UI004 | Multiple addition operators | 5 ++ 3 | Handle invalid sequence | Not Executed | Not Run |
| UI005 | Multiple multiplication operators | 5 ** 3 | Handle invalid sequence | Not Executed | Not Run |
| UI006 | Operator at beginning | + 5 | Handle according to input rules | Not Executed | Not Run |
| UI007 | Operator at end | 5 + | Prevent invalid evaluation | Not Executed | Not Run |
| UI008 | Multiple decimal zeros | 000.50 | Interpret correctly as 0.50 | Not Executed | Not Run |
| UI009 | Negative number | -10 + 5 | Display -5 if supported | Not Executed | Not Run |
| UI010 | Extremely long input | 1000 digits | Apply safe input limits | Not Executed | Not Run |
| UI011 | Decimal division | 10 / 3 | Display supported precision | Not Executed | Not Run |
| UI012 | Spaces in expression | 5 + 2 with spaces | Handle whitespace safely | Not Executed | Not Run |
| UI013 | Repeated percentage | 10%% | Reject or handle according to rules | Not Executed | Not Run |
| UI014 | Consecutive operators | 5 + * / 2 | Reject invalid expression | Not Executed | Not Run |
| UI015 | Repeated decimal point | 1.2.3 | Reject invalid number | Not Executed | Not Run |

## 5. Boundary and Edge Conditions

| ID | Boundary Condition | Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| BC001 | Zero addition | 0 + 0 | 0 | Not Executed | Not Run |
| BC002 | Zero subtraction | 0 - 10 | -10 | Not Executed | Not Run |
| BC003 | Zero multiplication | 0 * 100 | 0 | Not Executed | Not Run |
| BC004 | Zero division | 0 / 10 | 0 | Not Executed | Not Run |
| BC005 | Small decimal addition | 0.0001 + 0.0001 | 0.0002 | Not Executed | Not Run |
| BC006 | Large number multiplication | 999999999 * 999999999 | Correct result or safe range handling | Not Executed | Not Run |
| BC007 | Maximum input length | Maximum supported digits | Accept supported input | Not Executed | Not Run |
| BC008 | Beyond maximum input length | Maximum + 1 digit | Reject or handle safely | Not Executed | Not Run |
| BC009 | Negative result | 5 - 10 | -5 | Not Executed | Not Run |
| BC010 | Division precision | 1 / 3 | Correct supported decimal precision | Not Executed | Not Run |

## 6. Recovery Testing

| ID | Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| REC001 | Clear after invalid expression | Calculator resets correctly | Not Executed | Not Run |
| REC002 | New calculation after error | New calculation works | Not Executed | Not Run |
| REC003 | Delete after entering multiple digits | Last digit is removed | Not Executed | Not Run |
| REC004 | Calculate after division error | Calculator accepts a new calculation | Not Executed | Not Run |
| REC005 | Repeated clear and calculation | Application remains functional | Not Executed | Not Run |

## 7. Failure Validation Criteria

The application should:

1. Avoid unexpected crashes.
2. Reject unsupported input safely.
3. Display understandable error messages.
4. Prevent invalid expressions from producing misleading results.
5. Recover after an invalid operation.
6. Maintain correct calculation behaviour.
7. Avoid freezing during normal repeated usage.

## 8. Defect Reporting

When an actual failure is identified:

1. Assign a unique Bug ID.
2. Record the related test case ID.
3. Describe the problem.
4. Record reproduction steps.
5. Record expected and actual results.
6. Assign severity and priority.
7. Attach screenshot or execution evidence.
8. Track the issue through GitHub Issues.
9. Retest after the fix.

## 9. Execution Summary

Total Failure Scenarios: 15
Total Unexpected Input Scenarios: 15
Total Boundary Scenarios: 10
Total Recovery Scenarios: 5

Total Planned Scenarios: 45

Executed: 0
Passed: 0
Failed: 0
Blocked: 0
Not Run: 45

## 10. Conclusion

Failure and unexpected input testing helps identify weaknesses
that may not be discovered during normal functional testing.

The final testing conclusion will be prepared after executing
the scenarios and reviewing actual results.

Execution Status: Pending.
