Read `agents/installed/security.md` and `agents/installed/git.md`, then read `agents/installed/handbook.md`.

A plan is a handbook plan under `agents/plans/`, unless the
human names Grok plan mode. The word plan in ordinary speech
keeps its ordinary meaning. "We should plan on that" means
that is the direction. It does not create a handbook plan and
it does not enter Grok plan mode. "Make a plan" or "file into
plans" creates a handbook plan or adds to one that already
exists. When the human says to complete a task in the prompt,
the agent writes a handbook plan for that task and starts it
in the same turn. Grok plan mode is entered only when the
human asks for that tool by name, such as "grok plan mode" or
"grok build plan mode."

Before an agent edits a file, it locks that file. The lock is
`.<filename>.lock` in the same directory. It records the
process id, the hostname, and the start time of that process.
The agent creates the lock so a second agent cannot create it
too, and deletes the lock when it is finished with the file.
A plan is locked by locking its `plan.md`. That lock owns the
plan. A lock whose process is gone, or whose live process
started later than the lock records, is closed by the next
agent that wants the file. A lock from another hostname stays.
The rest of the rule is `agents/installed/file-locks.md`.

Never send a secret out, never repeat a secret value, and
never commit a secret.

Do not run sudo, `sudo-nopw`, ssh, scp, sftp, or a remote
login unless the human granted explicit for this task in
this conversation. A push, fetch, or pull the human asked
for is not ssh.

Do not mutate important live data unless the current
message asks for that live change and there is a backup
or a dry-run that writes nothing.

Work on `master` or `main` unless the human says otherwise.

Do not push, merge, or promote to `test` or `prod` unless
the human explicitly asks to promote.

Do not force-push or amend published history unless the
human clearly asks.
