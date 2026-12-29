# Day 4 — Five Conditional and Loop Exercises

## Objective
Solve five beginner problems using conditional branches and loops, including meaningful boundaries and invalid inputs.

## Concepts covered
Ordered conditions; validation; comparisons; iteration; counters; repeated multiplication; loop ranges.

## Explanation
Attempt each exercise first. The included code is a reference implementation. Tests are not a replacement for understanding: predict the result, run the program, and explain a boundary case.

## Practical exercises
Try each problem before reading the provided implementation. Include the boundary case and invalid-input behavior in your explanation.

1. **Ticket price by age:** under 5 costs 0, ages 5-17 cost 5, 18+ costs 10; negative age is invalid. Sample `18` → `10`; boundaries 0 and 5 are tested.
2. **Triangle classification:** return invalid for nonpositive sides or impossible triangle inequality; otherwise classify equal sides. Sample `(3,3,4)` → `isosceles`; `(1,2,3)` → `invalid`.
3. **Count even values:** loop through a list. Sample `[2,3,4]` → `2`; empty list → `0`.
4. **Multiplication table:** return the first ten multiples. Sample `3` → `[3,6,9,12,15,18,21,24,27,30]`; zero gives ten zeros.
5. **Factorial:** multiply integers from 2 through n; define `0! = 1`; negative input is invalid. Sample `5` → `120`.

## Source code
Solutions: `conditional_loops.py`. Tests: `test_conditional_loops.py`.

## Sample input
The module demo uses ages/sides/lists/numbers shown in `conditional_loops.py`.

## Expected output
```text
1. 10
2. isosceles
3. 2
4. [3, 6, 9, 12, 15, 18, 21, 24, 27, 30]
5. 120
```

## Actual execution result
Locally verified with `python -m unittest test_conditional_loops.py`: 5 test methods passed, covering threshold ages, triangle types and invalid sides, empty list, multiplication table, factorial zero, and negative values. Running `python conditional_loops.py` printed the documented outputs: `10`, `isosceles`, `2`, the ten multiples of 3, and `120`.

## What I learned
Student reflection: pending. Identify the problem where condition order matters and why.

## Challenges faced
Student reflection: pending; record your own attempt and debugging notes.

## Evidence screenshot placeholder
`[Capture your own terminal showing the exercise output and passing tests.]`

## Completion status
**Prepared; AI-assisted code locally tested.** Student solving, reflection, and screenshot are pending.
