# Day 4 — Windows Command-Line Navigation

## Objective
Practise safe navigation and basic file operations in Windows CMD and PowerShell.

## Concepts covered
Current directory, relative paths, listing, making/removing folders, copying/moving files, reading text files, and shell-specific command names.

## Explanation

CMD and PowerShell are different command interpreters. Some short names overlap but have different implementations and syntax. In PowerShell, `pwd` aliases `Get-Location`, `dir` aliases `Get-ChildItem`, and `cd` changes location. PowerShell `copy`, `move`, `type`, `mkdir`, and `rmdir` are aliases for PowerShell cmdlets; in CMD they are built-in commands. PowerShell cmdlets use verb-noun names and structured objects; CMD commands generally work with text. Check help with `Get-Help Get-ChildItem` or `help` in CMD.

| Task | CMD example | PowerShell equivalent |
|---|---|---|
| Show current location | `cd` | `Get-Location` or `pwd` |
| Change folder | `cd folder` | `Set-Location folder` or `cd folder` |
| List items | `dir` | `Get-ChildItem` or `dir` |
| Create folder | `mkdir practice` | `New-Item -ItemType Directory practice` or `mkdir practice` |
| Remove empty folder | `rmdir practice` | `Remove-Item practice` or `rmdir practice` |
| Copy a file | `copy a.txt b.txt` | `Copy-Item a.txt b.txt` or `copy a.txt b.txt` |
| Move/rename a file | `move a.txt folder\\` | `Move-Item a.txt folder\\` or `move a.txt folder\\` |
| Display text file | `type a.txt` | `Get-Content a.txt` or `type a.txt` |

**Safety:** practise only in a new folder created for this task. Check your current location before creating or removing anything. The `rmdir`/`Remove-Item` commands can remove data; do not experiment on personal or system folders.

## Practical exercises
In PowerShell, run each command separately and observe the output:
1. `Get-Location` (or `pwd`); then `Get-ChildItem` (or `dir`).
2. `New-Item -ItemType Directory -Name command_practice`; enter it with `Set-Location command_practice`.
3. Create `first.txt` using `Set-Content first.txt "Hello from PowerShell"`, copy it to `copy.txt`, then display `copy.txt` using `Get-Content`.
4. Make an empty folder with `New-Item -ItemType Directory -Name empty_folder`; remove only that empty folder with `Remove-Item empty_folder`.
5. Return to the parent directory using `Set-Location ..`; move or rename the practice file using `Move-Item` only after verifying the destination.
6. In CMD, separately compare `cd`, `dir`, `mkdir`, `type`, `copy`, `move`, and `rmdir` in a disposable folder.

## Source code
No program required. Commands are executed directly in the terminal. Do not paste a whole destructive command sequence without checking each path.

## Sample input
`Get-Location`; `Get-ChildItem`; `New-Item -ItemType Directory -Name command_practice`.

## Expected output
The current directory path, a listing of its contents, and confirmation/output showing a newly created practice folder. Exact listing depends on the machine.

## Actual execution result
PowerShell 5.1 commands were exercised in a newly created, uniquely named temporary folder and that exact temporary folder was removed afterward. `pwd` displayed the starting project location and then the temporary practice location; `dir` initially listed no entries. `copy` created a copy, and `type copy.txt` displayed `Hello from PowerShell`. After `move copy.txt moved.txt`, `dir` listed `first.txt` and `moved.txt`. `mkdir empty_folder` followed by `rmdir empty_folder` left `empty_folder` absent. User-specific portions of the observed paths are intentionally omitted. No CMD execution is claimed; the student should repeat the tasks and capture their own screenshot.

## What I learned
Student reflection: pending. Compare a PowerShell cmdlet with its CMD counterpart.

## Challenges faced
Student reflection: pending.

## Evidence screenshot placeholder
`[Capture your own PowerShell terminal showing the safe practice-folder commands and outputs.]`

## Completion status
**Prepared.** Student command practice and screenshot pending.
