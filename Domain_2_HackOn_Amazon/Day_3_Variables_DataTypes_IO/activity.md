# Day 3 — Variables, Data Types, and Input/Output

## Objective
Practise Python strings, integers, floats, input conversion, arithmetic, and readable output.

## Concepts covered
Variable assignment; `str`, `int`, `float`; `input()`; `strip()`; multiplication; floor division and remainder; validation.

## Explanation
The three exercises use text fields for an introduction, numeric fields for an order total, and integer division/remainder to convert minutes into hours and minutes. Convert keyboard input from text before calculation and check invalid ranges.

## Practical exercises
1. **Introduction:** sample name `Sam`, language `Python` → `Sam is learning Python.` Empty fields are rejected.
2. **Order total:** unit price `2.50`, quantity `4` → `10.00`; quantity zero yields 0; negative values are rejected.
3. **Minutes:** `135` → `(2, 15)` (2 hours, 15 minutes); zero → `(0, 0)`; negative input is rejected.

## Source code
Run `python basics_exercises.py`; tests are in `test_basics_exercises.py`.

## Sample input
```text
Name: Sam
Programming language: Python
Unit price: 2.5
Quantity: 4
```

## Expected output
```text
Sam is learning Python.
Order total: 10.00
Duration: 2 h 15 min
```

## Actual execution result
Locally verified with `python -m unittest test_basics_exercises.py`: 5 test methods passed, including blank text, zero quantity/minutes, and invalid negative values. The interactive sample was run with `Sam`, `Python`, price `2.5`, and quantity `4`; output included `Sam is learning Python.`, `Order total: 10.00`, and `Duration: 2 h 15 min`. Student should repeat with their own input and capture a screenshot.

## What I learned
Student reflection: pending. Explain why `135 // 60` and `135 % 60` produce the hour/minute pair.

## Challenges faced
Student reflection: pending.

## Evidence screenshot placeholder
`[Capture your actual program run with your own test values.]`

## Completion status
**Prepared; AI-assisted code locally tested.** Student practice and reflection pending.
