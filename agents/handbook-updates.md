# Handbook updates

When to use: Updating the agent handbook, or rolling the catalog out to repos that already use it.

The catalog version is `catalog_version` in
`agents/installed/.meta.toml`. Changes since a version
are `agent-handbook changelog <version>`. The file is
`agent-handbook-catalog/changelog.md`. Headings are
`## <version>`, newest first. A newer entry replaces an
older one when they describe the same rule. Skip the
older entry. Versions before 0.9.15 have no entry.

A tree is on agent-handbook when `agents/roles/`
exists, root `agents.py` is absent or is the retired
stub that does not compose `AGENTS.md`, and either
`agents/installed/handbook.md` or `agents/handbook.md`
exists. Leave a tree whose `agents.py` composes
`AGENTS.md`. Do not `init`, `migrate`, or
`migrate-layout` that tree.

Look under `~/dev` and `~/Desktop`. Nested handbooks
that share a git repo are one update. A nested
directory with its own `.git` is its own update. Do
not commit the parent gitlink when that nested HEAD
moves. Skip `agents/.quarantine/`.

Record the repo's catalog version, then run
`agent-handbook update` with no `--all` and no
`--force`. The command refreshes `agents/installed/`
and root `AGENTS.md`. It does not copy
`agent-handbook-catalog/handbook/` into a project
that already has those files. Carry the seed changes
since the recorded version:

- The every-turn handbook file is
  `agents/installed/handbook.md`. Do not insert a
  section into `agents/handbook.md`. Do not keep
  that path as the file root `AGENTS.md` names.
  After update has installed
  `agents/installed/handbook.md` and root
  `AGENTS.md` names it, remove a project
  `agents/handbook.md` that has no `extends:`.
- How the parts fit is
  `agents/architecture/facts.md`. There is no
  `agents/architecture.md`. A file at that path
  is not how the parts fit. Do not recreate that
  file. Apply a seed change to `facts.md` only
  when that file is still the seed.
- Leave each other handbook seed the command
  does not copy when the project has rewritten
  that file. Apply the seed change only when
  that file is still the seed.
- A project that already has
  `agents/roles/developer.md` or
  `agents/roles/code-reviewer.md` still receives
  the new follow-through sentences from that seed,
  even when the file is no longer the seed. Add
  the sentences about documentation this change
  makes stale, and about the acceptance tests
  named from the symbols the diff touched. Do not
  replace the file with the seed. Keep a sentence
  the project added. Do not add that duty to the
  regression role.

Do not hand-edit `agents/installed/` or root
`AGENTS.md`. Do not edit the catalog during a
rollout. If update moves a file out of
`agents/installed/`, name that path.

After the update, create `agents/plans/handbook-update/`
or bring that plan up to date if it exists. The plan
names the catalog version from before the update and
the version now installed. It tells agents to bring
the code in line with `agent-handbook changelog`
for that range. It does not make those product edits.
Each correction is a plan named `handbook-<topic>`.
Related corrections share one plan.
`handbook-update` lists them.

The same plan reads the plans already in the repo.
A handbook may be updated again before that work is
finished, so check on every update. A plan whose
instructions disagree with the installed handbook is
rewritten to match, or dropped.

Plans opened before catalog 0.9.18 may not use the
`handbook-` prefix. The first `handbook-update` in a
repo says so. Find those plans by what they change,
not only by the prefix. After that repo has finished
the handbook plans opened for 0.9.18, every later
handbook plan uses the prefix.

Stage only the handbook paths this update changed,
including `agents/plans/handbook-update/` and any
handbook plan this update rewrote. Leave every other
dirty path unstaged.

Commit on `master` or `main`. Fetch first. Push when
that branch has an origin and was even with it before
this commit, so the push publishes only this update.
If the branch was already ahead, commit and do not
push, and report the ahead count. Push anyway only
when the current message says to publish that repo.
No origin means commit only. If fetch fails, still
update and commit, and do not push. Do not
force-push. Do not push `test` or `prod`.

When the change is to the catalog itself, a `files/`
row needs a version bump and a `sha256` of that file.
`agent-handbook update` stops when the hash does not
match. Handbook seeds under
`agent-handbook-catalog/handbook/` are not `[[files]]`
rows. A seed change bumps `catalog_version` once.
The same change adds a changelog entry headed by
that version.
