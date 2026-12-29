# Day 3 — Python Basics: Variables, Types, Input, and Output

## Objective
Practise storing values, identifying data types, receiving keyboard input, converting input, and displaying output.

## Concepts covered
Variables; `str`, `int`, and `float`; `input()`; numeric conversion; formatted strings; simple validation.

## Explanation
`input()` always returns text. Convert it before arithmetic: `age = int(input(...))`. A variable name labels a value, and `type(value)` can inspect its type. `make_profile` checks sensible boundaries before formatting the result.

## Practical exercises
1. Run the sample profile program and identify the types of each converted value.
2. Try a name with surrounding spaces; observe trimming.
3. Try an empty name, negative age, and mark above 100; explain each validation message.
4. Modify your own copy to include one additional data field.

## Source code
See `python_basics.py` and `test_python_basics.py`.

## Sample input
```text
Name: Asha
Age in years: 19
Average mark (0-100): 87.25
```

## Expected output
```text
Asha is 19 years old; average mark: 87.2%.
```

## Actual execution result
Focused test suite: 5 tests passed, including age 0, mark 100, blank name, negative age, and an out-of-range mark. The interactive sample was run with `Asha`, `19`, and `87.25`; actual program output: `Asha is 19 years old; average mark: 87.2%.` Student should repeat the run with their own input and capture their own screenshot.

## What I learned
Student reflection: pending. In your own words, explain why `input()` needs conversion before numeric comparison.

## Challenges faced
Student reflection: pending.

## Evidence screenshot placeholder
`[Capture your terminal running python_basics.py with your own sample input.]`

## Completion status
**Prepared; AI-assisted code locally tested.** Student practice and reflection are pending.
