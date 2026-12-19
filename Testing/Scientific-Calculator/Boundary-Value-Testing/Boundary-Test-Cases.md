# Scientific Calculator - Boundary Value Test Cases

| ID | Boundary Scenario | Input | Expected Behaviour | Status |
|---|---|---|---|---|
| SC-BV-001 | Square root at zero | sqrt(0) | 0 | Not Run |
| SC-BV-002 | Square root of smallest supported positive input | Minimum supported positive value | Correct result within supported precision | Not Run |
| SC-BV-003 | Square root below domain | sqrt(-1) | Safe domain error | Not Run |
| SC-BV-004 | Logarithm at one | log(1) | 0 | Not Run |
| SC-BV-005 | Logarithm at zero | log(0) | Safe error handling | Not Run |
| SC-BV-006 | Logarithm of negative value | log(-1) | Safe domain error | Not Run |
| SC-BV-007 | Factorial at zero | 0! | 1 | Not Run |
| SC-BV-008 | Factorial at one | 1! | 1 | Not Run |
| SC-BV-009 | Factorial at negative one | (-1)! | Safe domain error | Not Run |
| SC-BV-010 | Sine at zero degrees | sin(0°) | 0 | Not Run |
| SC-BV-011 | Sine at 90 degrees | sin(90°) | 1 | Not Run |
| SC-BV-012 | Tangent at 90 degrees | tan(90°) | Safe handling of undefined result | Not Run |
| SC-BV-013 | Inverse sine lower limit | asin(-1) | -90° in degree mode | Not Run |
| SC-BV-014 | Inverse sine upper limit | asin(1) | 90° in degree mode | Not Run |
| SC-BV-015 | Inverse sine outside domain | asin(1.1) | Safe domain error | Not Run |
| SC-BV-016 | Zero exponent | 5^0 | 1 | Not Run |
| SC-BV-017 | Zero base and positive exponent | 0^3 | 0 | Not Run |
| SC-BV-018 | Zero base and zero exponent | 0^0 | Defined and documented behaviour | Not Run |
| SC-BV-019 | Minimum input length | Smallest valid expression | Correct calculation | Not Run |
| SC-BV-020 | Maximum input length | Maximum supported expression length | Safe processing or validation | Not Run |

Note: Determine the actual input length, numerical range and precision limits from the application requirements before finalising maximum/minimum boundary expectations.
