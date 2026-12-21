# Handbook update

**Rank:** 3

## Goal

The catalog was 0.9.23 and is now 0.9.24. A later
agent brings the code in line with
`agent-handbook changelog 0.9.23`. This plan does not
make those product edits. Each correction is a
`handbook-<topic>` plan, and this file lists them.
This plan stays off the queue.

`agents/agent-handbook.toml` was written from the ids
already installed. No note left an id out.

## Guide

[`handbook.md`](../../handbook.md), Handbook updates.
The procedure is [`handbook-updates.md`](../../handbook-updates.md).
The range is that changelog command. A newer entry
replaces an older one on the same rule. Do not copy
the changelog into this plan.

## Checks

`catalog_version` in `agents/installed/.meta.toml` is
`0.9.24`. `agent-handbook update` refreshed scripting
to 2.12.0. It left root `AGENTS.md`. It did not
migrate a legacy layout. Nothing moved out of
`agents/installed/`. `agents.py` was not restored.
This plan is absent from [`../../priority.md`](../../priority.md).

## This tree

The handbook plans opened for 0.9.18 are finished.
That `handbook-update` is archived. Later handbook
plans use the `handbook-` prefix.

Catalog 0.9.24 changed no handbook seeds. This
update does not edit `agents/handbook.md`, the role
files, `agents/plans/README.md`, or the architecture
files.

Read on this update:

- [handbook-xdg](../handbook-xdg/plan.md) still waits
  on the human for the runtime sentences. It does not
  keep a reserved-name list, reject a user label
  because it equals a command word, or put a user
  label in a command slot. Not rewritten. Not
  dropped. It stays at rank 5. It was already on the
  queue. This update does not add it again.
- [source-split](../source-split/plan.md) uses 1200
  lines. 0.9.24 does not change that count. Not
  rewritten. Not dropped.
- The other active plans do not disagree with the
  installed handbook. None tells an agent to keep a
  reserved-name list so a user label cannot match a
  command word, to reject a user label because it
  equals a command word, or to put a user label in a
  slot that takes a command. Not rewritten. Not
  dropped:
  [border-ask](../border-ask/plan.md),
  [preview-color-picker](../preview-color-picker/plan.md),
  [accept-self-overlap](../accept-self-overlap/plan.md),
  [window-clarity](../window-clarity/plan.md),
  [run-log-label](../run-log-label/plan.md),
  [island-segments](../island-segments/plan.md),
  [extension-doc-drift](../extension-doc-drift/plan.md),
  [responsive-run](../responsive-run/plan.md),
  [start-disabled-reason](../start-disabled-reason/plan.md),
  [concavity](../concavity/plan.md),
  [segment-publish](../segment-publish/plan.md),
  [control-names](../control-names/plan.md),
  [surround-doc](../surround-doc/plan.md),
  [_bugs](../_bugs/plan.md),
  [make-ready](../make-ready/plan.md),
  [surround-cavern](../surround-cavern/plan.md),
  [weedlib-index](../weedlib-index/plan.md),
  [step-timer](../step-timer/plan.md),
  [design-copy](../design-copy/plan.md),
  [surround-and-conquer](../surround-and-conquer/plan.md),
  [ready-fixes](../ready-fixes/plan.md),
  and [piece-border](../piece-border/plan.md).

`_template` was not a plan. Archived plans were not
reopened. No plan was dropped. The uncommitted
removal of `agents/plans/waste-width/` was left
untouched. That plan was not reopened.

## Leftover

`agents/architecture.md` still says "Opening a plan
does not write this file." That file is a rewritten
guide. This update does not edit it, and it does not
open a plan whose job is to edit it.

`agents/acceptance.md` still says "before or with the
plan" on the sentence that amends that file. Same
leave.

`local-agents` is not installed. This update did not
pass `--all`. Do not open a plan only for that.

## Corrections

Nothing lags the command-words rule. No new
`handbook-<topic>` plan was opened.
[handbook-xdg](../handbook-xdg/plan.md) remains the
earlier correction. No product file namespaces a home
by hostname. No product file copies an uncommitted
tree onto another checkout.
