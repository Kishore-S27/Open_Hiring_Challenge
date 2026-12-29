# Day 2 — IDE, Runtime, Git, and First Program

## Objective
Verify the available programming tools and run a small working Python program.

## Concepts covered
IDE/editor, interpreter/runtime, Git, terminal, input, and output.

## Explanation
Run `python verify_environment.py`, `python --version`, and `git --version` in this folder. The project is open in VS Code, but the VS Code version and `code` command were not independently checked. The Python and Git versions are observations from the current workspace only.

## Practical exercises
1. Run the environment checks.
2. Run `python hello_challenge.py` and enter your own name.
3. Run it again with blank input and compare the fallback greeting.

## Source code
`verify_environment.py` checks Python/Git. `hello_challenge.py` is the working program.

## Sample input
```text
What name should the program use? Sam
```

## Expected output
```text
Hello, Sam! Keep practising Python.
```
Blank input should produce `Hello, learner! Keep practising Python.`

## Actual execution result
Python 3.14.3 and Git 2.51.0.windows.1 were detected; the environment script exited successfully. `hello_challenge.py` was run with input `Sam` and printed `Hello, Sam! Keep practising Python.` The blank-input branch is included but still should be tried by the student in VS Code.

## What I learned
Student reflection: pending. Explain the difference between an editor and the Python runtime.

## Challenges faced
Student reflection: pending. VS Code version was not independently queried.

## Evidence screenshot placeholder
`[Capture your real VS Code terminal showing the program and your chosen input.]`

## Completion status
**In progress.** Python/Git identified; student program run and screenshot pending.
