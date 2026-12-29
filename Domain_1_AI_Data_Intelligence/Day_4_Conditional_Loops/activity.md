# Day 4 — Five Conditional and Loop Exercises

## Objective
Practise decisions, repetition, validation, and tracing output through five short problems.

## Concepts covered
`if`/`elif`/`else`, comparisons, `range`, loops, counters, accumulators, modulo, and boundary validation.

## Explanation
Read one problem at a time and try your own solution before reading the provided functions. Conditions select a branch; loops repeat work. Check boundaries (zero, threshold values, and invalid ranges) because off-by-one mistakes often occur there.

## Practical exercises
Try each problem before reading the provided implementation. For each, predict the result and describe the boundary case.

1. **Classify a number:** report positive, negative, or zero. Sample `-3` → `negative`; edge `0` → `zero`.
2. **Convert score to grade:** ranges are A ≥ 90, B ≥ 80, C ≥ 70, D ≥ 60, otherwise F; accept only 0-100. Sample `80` → `B`; boundary `60` → `D`; invalid `101` raises a clear error.
3. **Sum from 1 to n:** use a loop; n must be nonnegative. Sample `5` → `15`; edge `0` → `0`; `-1` is invalid.
4. **Count vowels:** count a/e/i/o/u without case sensitivity. Sample `"Data"` → `2`; empty string → `0`.
5. **FizzBuzz through n:** multiples of 3 become Fizz, multiples of 5 Buzz, and both FizzBuzz; n must be at least 1. Sample `5` → `['1','2','Fizz','4','Buzz']`; at 15 the last item is `FizzBuzz`; zero is invalid.

## Source code
Solutions are in `conditional_loops.py`; focused tests are in `test_conditional_loops.py`.

## Sample input
The module demonstration calls the functions with `-3`, `80`, `5`, `"Data"`, and `5`.

## Expected output
```text
1. negative
2. B
3. 15
4. 2
5. ['1', '2', 'Fizz', '4', 'Buzz']
```

## Actual execution result
Locally verified with `python -m unittest test_conditional_loops.py`: 5 test methods passed. Running `python conditional_loops.py` printed `negative`, `B`, `15`, `2`, and `['1', '2', 'Fizz', '4', 'Buzz']` for the documented demonstration inputs. Tests cover each exercise, boundaries, and invalid ranges. Student should repeat the module and test runs independently.

## What I learned
Student reflection: pending. Explain which exercise used a counter and which used an accumulator.

## Challenges faced
Student reflection: pending; record any issue encountered while solving before consulting the provided solution.

## Evidence screenshot placeholder
`[Capture your own terminal showing the test run and at least one exercise output.]`

## Completion status
**Prepared; AI-assisted code locally tested.** Student solving, reflection, and screenshot are pending.
