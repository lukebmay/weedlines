# handbook-bugs-dir

**Rank:** 3

## Goal

Bugs live at `agents/plans/bugs/`, with no leading
underscore. This repo still has `agents/plans/_bugs/`.
Move that directory to `agents/plans/bugs/` and retarget
links that name `_bugs`. This file records the correction.
It does not do the move.

## Checks

`agents/plans/_bugs/` is gone. `agents/plans/bugs/plan.md`
is that same plan. Links under `agents/` that named
`_bugs` name `bugs`. The queue row uses the new path.

This plan stays off the queue.
