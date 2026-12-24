# File locks

When to use: Before editing a file, taking a plan, or writing a row of agents/priority.md.

- The lock is `.<filename>.lock` beside the file.
  `cli/secsto` locks as `cli/.secsto.lock`. A plan locks as
  `agents/plans/<name>/.plan.md.lock`.
- The lock records the process id, the hostname, and the
  start time of that process. The start time is when the
  operating system started the process. The agent reads it
  when it creates the lock.
- The create fails when the lock file already exists. Two
  agents cannot both create it.
- The agent that creates a file lock deletes it when that
  agent is finished with the file. The agent that locks
  `plan.md` deletes that lock when it leaves the plan. The
  agent that locks `agents/priority.md` deletes that lock
  when the row is written.
- A missing process closes the lock. A live process whose
  start time is later than the start time in the lock closes
  the lock. The next agent that wants the file deletes that
  lock and creates its own. A lock whose hostname is another
  machine stays.
- A live lock on `plans/<name>/plan.md` owns that plan. Another
  agent leaves its `tasks/`, its `priority.md`, the product
  files that plan names, and its row in `agents/priority.md`
  alone.
- The orchestrator holds the plan lock. A delegate does not
  create a second lock on `plan.md`. The agent that edits a
  product file creates that file's lock.
- Two agents may lock different files in one directory. A
  directory does not have one lock of its own.
- `in-progress` means some work has been done. It does not
  name an owner.
- `.gitignore` contains the line `.*.lock`. That line matches
  `.secsto.lock` and `.plan.md.lock`. It does not match
  `Cargo.lock`. The agent does not commit a lock. Init and
  update add the line when it is missing.
