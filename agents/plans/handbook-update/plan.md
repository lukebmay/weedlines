# Handbook update

**Rank:** 3

## Goal

The catalog was 0.9.24 and is now 0.9.25. A later
agent brings the code in line with
`agent-handbook changelog 0.9.24`. This plan does not
make those product edits. Each correction is a
`handbook-<topic>` plan, and this file lists them.
This plan stays off the queue.

`agents/agent-handbook.toml` already listed the ids
that are installed. No note left an id out. This
update did not install or uninstall an id.

## Guide

[`handbook.md`](../../handbook.md), Handbook updates.
The procedure is [`handbook-updates.md`](../../handbook-updates.md).
The range is that changelog command. A newer entry
replaces an older one on the same rule. Do not copy
the changelog into this plan.

## Checks

`catalog_version` in `agents/installed/.meta.toml` is
`0.9.25`. `agent-handbook update` refreshed scripting
to 2.12.1 and testing to 3.1.5. Both gained
`requires:` in front matter. It left root `AGENTS.md`.
It did not migrate a legacy layout. Nothing moved out
of `agents/installed/`. `agents.py` was not restored.
This plan is absent from [`../../priority.md`](../../priority.md).

## This tree

The handbook plans opened for 0.9.18 are finished.
That `handbook-update` is archived. Later handbook
plans use the `handbook-` prefix.

Catalog 0.9.25 is the requires reading order. This
update inserted that paragraph into
[`handbook.md`](../../handbook.md) and kept the
sentences already there. The glossary extension and
override rows now say the link is front matter
`extends:` and that there is no `extensions/` or
`overrides/` directory.

`agents/architecture.md` sat beside
`agents/architecture/`. The directory is in force, so
this update removed the file. The filled index now
lives in [`architecture/facts.md`](../../architecture/facts.md):
what is being built, how the parts fit, and which file.
No new product fact was added. The architecture row in
the glossary names that file. There is no
`agents/architecture.md`.

`agents/project.md` What this is uses the README
sentence. Stack and Conventions use the README
sentences for the Inkscape extension, Python, a Qt
binding (PyQt5, PyQt6, or PySide6), optional
`pyclipper` for island-hop, pytest in the dev extra,
`WEEDLINES_LOG`, `./install`, and `weedlines install`.

Read on this update:

- [handbook-xdg](../handbook-xdg/plan.md) still waits
  on the human for the runtime sentences. It does not
  keep a reserved-name list, reject a user label
  because it equals a command word, or put a user
  label in a command slot. It does not tell an agent
  to skip a required file or to loop a requires
  cycle. Not rewritten. Not dropped. It stays at
  rank 5. It was already on the queue. This update
  does not add it again.
- [source-split](../source-split/plan.md) uses 1200
  lines. 0.9.25 does not change that count. Its guide
  opens [`architecture/facts.md`](../../architecture/facts.md)
  instead of the removed index. Not dropped.
- The other active plans do not disagree with the
  installed handbook. None tells an agent to keep a
  reserved-name list so a user label cannot match a
  command word, to reject a user label because it
  equals a command word, or to put a user label in a
  slot that takes a command. None tells an agent to
  skip a required file, to loop a requires cycle, or
  to treat a sentence that says open a file only when
  it is relevant as a dependency. Not rewritten. Not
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

`agents/acceptance.md` still says "before or with the
plan" on the sentence that amends that file. This
update does not edit it.

[`roles/orchestrator.md`](../../roles/orchestrator.md)
now reads `architecture/facts.md` and still reads
every part file. That "every part" sentence is the
project's. This update did not replace it.

[`conflicts-resolved.md`](../../conflicts-resolved.md)
still links `architecture.md` inside the section that
file says not to rewrite. This update does not edit
that section.

`local-agents` is not installed. This update did not
pass `--all`. Do not open a plan only for that.

## Corrections

Nothing in the product lags the requires rule. No new
`handbook-<topic>` plan was opened.
[handbook-xdg](../handbook-xdg/plan.md) remains the
earlier correction. No product file namespaces a home
by hostname. No product file copies an uncommitted
tree onto another checkout.
