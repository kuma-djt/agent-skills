---
name: "phase-closeout"
description: "Close out a build phase before the next one starts: back up, settle branches, tidy folders and readmes, stop leftover processes, clear disk. Use at the end of any phase or release, or when the user says \"close out\"."
---

# phase-closeout

A phase is not done when its gate passes. It is done when the work is safe, the workspace is clean, and the next phase can start without tripping over the last one. This skill exists because of real misses: a second and third build folder made because a leftover process held the first, a build folder pushed to a public branch by `git add -A`, a drive down to 164 MB free in the middle of a run, and 37 branches nobody had sorted.

Run it at the end of every phase and every release, before the next prompt is written. It works for any project with a repo and a working folder.

## Rules

- **Report first, then act.** Start with a short inventory. Do the safe steps. List everything else under "Needs the owner".
- **Never delete what cannot be rebuilt or is not backed up.** Build output, caches and temp copies can go. Source, recordings, evidence, packets, trained models and anything uncommitted cannot, until it is committed, backed up, or the owner says so.
- **Deletes, force pushes, branch deletes on a remote, merges to main, tags and releases need the owner's yes.**
- **Say what was not checked.**
- **Numbers, not adjectives.** Free space before and after, in GB. Sizes of what was removed. Counts of branches.

## The steps

### 1. Inventory
- Free disk space on each drive in use.
- The ten largest folders under the project, the temp areas it uses, and any extra worktrees.
- Every running process the phase started (agents, hosts, stand-ins, recorders, copiers, servers), with its id.
- Every branch, local and remote: merged or not, last commit date, and whether a phase still needs it.
- Uncommitted and untracked files in every repo and worktree the phase touched.

### 2. Secure
- Commit what belongs in git. Never `git add -A`; add by name.
- Run the push scan before any push. Push the branches that should be on the remote.
- For what does not belong in git (recordings, evidence, models, large films): confirm it sits in the project's agreed backup place, or name it under "Needs the owner".
- Confirm no secret, key, user path or private name is in anything pushed.

### 3. Branches and worktrees
- A branch whose work is merged into its successor: list it for deletion.
- A branch that is the live tip of unreleased work: keep it and say what it holds.
- A worktree nobody is using: list it for removal, with its size.
- Remote branch deletes go under "Needs the owner" with the exact command.

### 4. Processes
- Stop every process the phase started that is not meant to keep running. If a stop is refused, name the process, its id and what it is holding (a port, a file lock, a build folder).
- A leftover process that holds a build folder is the usual cause of duplicate build folders. Check for that first.

### 5. Disk
- Remove build output that can be rebuilt: extra build folders, debug builds, old release folders already published, caches, temp copies of evidence already in a packet.
- Keep one working build if the next phase needs it.
- Target: at least 20 GB free, or the project's own number, before the next phase starts. If the project is not what is filling the drive, say so plainly: name the project's total size against the drive's used space, so the owner knows to look elsewhere.

### 6. Tidy
- Each top-level folder has a README that says what it is and whether it is live or kept as a record.
- Docs for the phase are where the project keeps them: packet, decisions, questions answered or carried forward by number.
- The project's roadmap or status page says the phase is closed and names what is next.
- Open questions are either answered, carried forward by number, or logged wherever the project tracks decisions.

### 7. Verify
- A fresh clone of the live branch builds and passes its tests.
- Nothing the phase started is still running unless listed as meant to.
- Free space is above the target.

## Report format

Lead with one line: **Closed**, or **Not closed: N items open**.

Then:
- **Disk:** free before, free after, what was removed and its size.
- **Secured:** what was committed and pushed, and where the non-git files are backed up.
- **Branches:** kept (with why), listed for deletion.
- **Processes:** stopped, still running on purpose, could not stop.
- **Needs the owner:** each item with the exact command or click.
- **Not checked,** and why.

Write the result to the project's log, signed the way the project signs entries.