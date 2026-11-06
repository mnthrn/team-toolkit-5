# Report: Team Toolkit (Team 5)

## 1. Merge Conflict

### How it looked

File: `schedule.md`. Two branches changed the same line:

- `feature/nazia-schedule`: `Project meeting: Sunday at 10 AM`
- `feature/afif-schedule`: `Project meeting: Sunday at 4 AM`

After Nazia's PR was merged, my PR showed "This branch has conflicts that must be resolved". Git marked the file like this:

<<<<<<< HEAD
Project meeting: Sunday at 8 AM

Project meeting: Sunday at 12 AM

>>>>>>>>>main



Screenshot: https://drive.google.com/drive/folders/1yrvNpDOqryN6dvPSZvP0_kUIvJoI4Qj8

### How I resolved it

1. In GitHub Desktop I clicked Branch, then Update from main.
2. GitHub Desktop reported the conflict and I opened schedule.md in VS Code.
3. We agreed on the final time, kept one line and deleted the conflict markers.
4. I saved the file and clicked Continue merge, then Push origin.
5. The PR no longer showed a conflict and was approved and merged.

## 2. History Tasks (Part 6)

Screenshots folder (Google Drive link): [PASTE DRIVE LINK HERE]

| Task | Done by | Screenshot |
|---|---|---|
| View a commit's diff in History | Afif | [ ] |
| Revert a deliberate bug through a PR | Afif | [ ] |
| Stash changes, switch branches, restore | Afif | [ ] |
| Amend an unpushed commit | Afif | [ ] |
| Blame a file on GitHub.com | Afif | [ ] |
| Branch graph (Insights, Network) | Afif | [ ] |

(Every teammate repeats this table for their own tasks.)

## 3. Reflection (Afif)

[Write 4 to 6 lines in your own words: what you learned, what was hard, what you would do differently. This must be your own, per the assignment.]
