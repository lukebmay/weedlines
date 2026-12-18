# Handbook update

**Rank:** 3

## Goal

The catalog installed here is 0.9.23. It was 0.9.20.
A later agent brings the code in line with
`agent-handbook changelog 0.9.20`. This plan does not
make those product edits. Each correction is a
`handbook-<topic>` plan, and this file lists them.
This plan stays off the queue.

## Guide

[`handbook.md`](../../handbook.md), Handbook updates.
The procedure is [`handbook-updates.md`](../../handbook-updates.md).
The range is that changelog command. A newer entry
replaces an older one on the same rule. Do not copy
the changelog into this plan.

## Checks

`catalog_version` in `agents/installed/.meta.toml` is
`0.9.23`. `agent-handbook update` refreshed git to
2.3.1 and scripting to 2.11.0. It left root `AGENTS.md`.
It did not migrate a legacy layout. Nothing moved out
of `agents/installed/`. `agents.py` was not restored.
This plan is absent from [`../../priority.md`](../../priority.md).

## This tree

The handbook plans opened for 0.9.18 are finished.
That `handbook-update` is archived. Later handbook
plans use the `handbook-` prefix.

`agents/handbook.md` matched the pre-0.9.23 seed.
Its Handbook updates section now points at
`agents/handbook-updates.md`.

`agents/roles/delegate.md` and
`agents/roles/orchestrator.md` are rewritten guides.
This update does not edit them. The regression
sentence and the disposable-pass link stay out of
those files.

Read on this update:

- [handbook-xdg](../handbook-xdg/plan.md) still waits
  on the human for the runtime sentences. It named
  scripting 2.10.0, and that file told a resolver to
  append `hosts/<hostname>`. The installed rule does
  not. The plan now follows the installed scripting
  file and forbids that directory. It stays at rank
  5. It was already on the queue. This update does
  not add it again. Not dropped.
- [source-split](../source-split/plan.md) uses 1200
  lines. 0.9.23 does not change that count. Not
  rewritten. Not dropped.
- The other active plans do not disagree with the
  installed handbook. Not rewritten. Not dropped:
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

Archived plans were not reopened. No plan was dropped.
The uncommitted removal of `agents/plans/waste-width/`
was left untouched. That plan was not reopened.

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

No new `handbook-<topic>` plan was opened.
[handbook-xdg](../handbook-xdg/plan.md) remains the
earlier correction. No product file namespaces a home
by hostname. No product file copies an uncommitted
tree onto another checkout.
