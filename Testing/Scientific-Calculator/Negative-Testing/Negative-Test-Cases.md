# Scientific Calculator - Negative Test Cases

| ID | Test Scenario | Input | Expected Behaviour | Status |
|---|---|---|---|---|
| SC-NEG-001 | Empty input | Blank expression | Safe validation | Not Run |
| SC-NEG-002 | Division by zero | 8 / 0 | Error handling; no crash | Not Run |
| SC-NEG-003 | Invalid operator sequence | 5 + * 2 | Reject invalid expression | Not Run |
| SC-NEG-004 | Missing operand | 5 + | Reject incomplete expression | Not Run |
| SC-NEG-005 | Missing closing bracket | (5 + 2 | Show safe validation | Not Run |
| SC-NEG-006 | Extra closing bracket | 5 + 2) | Reject invalid expression | Not Run |
| SC-NEG-007 | Multiple decimal points | 2.3.4 | Reject or safely validate | Not Run |
| SC-NEG-008 | Invalid characters | abc123 | Reject unsupported input | Not Run |
| SC-NEG-009 | Negative square root | sqrt(-9) | Safe domain error handling | Not Run |
| SC-NEG-010 | Invalid logarithm | log(-2) | Safe domain error handling | Not Run |
| SC-NEG-011 | Negative factorial | (-4)! | Safe domain error handling | Not Run |
| SC-NEG-012 | Tangent near undefined point | tan(90°) | Safe handling of undefined result | Not Run |
| SC-NEG-013 | Extremely large number | Very large input | No crash or uncontrolled behaviour | Not Run |
| SC-NEG-014 | Extremely small number | Very small decimal | Safe and consistent result | Not Run |
| SC-NEG-015 | Repeated operators | 5 ++ 2 | Defined validation behaviour | Not Run |
| SC-NEG-016 | Input only operators | + - * / | Reject incomplete expression | Not Run |
| SC-NEG-017 | Invalid inverse trigonometry | asin(2) | Safe domain error handling | Not Run |
| SC-NEG-018 | Invalid exponent | Unsupported exponent expression | Safe validation | Not Run |
| SC-NEG-019 | Repeated equals | Press equals repeatedly | No unexpected crash or corruption | Not Run |
| SC-NEG-020 | Rapid input | Enter characters rapidly | Application remains stable | Not Run |
