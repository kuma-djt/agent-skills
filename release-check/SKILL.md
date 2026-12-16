---
name: "release-check"
description: "Use right after publishing a GitHub release or making a repo public to verify, as a signed-out stranger would, that the release, download, docs, settings and CI all work. Reports only."
---

# Release check

Run this after every published release and after any repo goes public. A release is not done when the button is pressed. It is done when a stranger can find it, download it, verify it and run it.

This skill exists because of real misses on a first launch: a release published with no files attached, so the README's download link was dead for six hours; a tag typed as `v.0.1.0`; a duplicate draft left behind; a build that carried the builder's user folder inside the program.

## Rules

- **Check as a stranger.** Do every public check signed out: plain `curl` with no token, or a private browser window. A check that passes only with the owner's sign-in has not passed.
- **Report, do not fix.** Anything that publishes a file, moves or deletes a tag, deletes a release or branch, or rewrites history needs the owner's explicit yes. List it under "Needs the owner".
- **Say what was not checked.** A check you could not run is "not checked", never "pass".
- **Evidence for every line.** A status code, a hash, a command's output, or the exact text seen.

## Inputs

Ask for these only if they cannot be found in the repo or the project notes:

- owner/repo, and the version just released (for example `0.1.0`)
- the commit the release should sit on, and the commit the download was built from
- the expected SHA-256 of each download, if recorded
- the project's list of things that must never be public (private repo names, old project names, private document names, personal emails, local paths). Look in CLAUDE.md first.

## The checks

### A. The release itself

1. `releases/latest` answers 200 and is the version just released.
2. The tag is exactly `v<version>`, matching `^v\d+\.\d+\.\d+$`. No stray dots, spaces or capitals.
3. The tag points at the intended commit, and that commit is on the default branch.
4. It is published: not a draft, not marked pre-release unless intended.
5. Every expected file is attached: each download and its `.sha256`.
6. No leftover draft or duplicate release for the same version.
7. The notes say what the release is, and give each SHA-256 or point to the `.sha256` file, whichever the README promises.

### B. The download, as a stranger

1. Fetch each file through the same link the README gives (`releases/latest/download/<file>`), signed out. Expect 200.
2. Compute its SHA-256. It must match the `.sha256` file, the release notes and the project's own record.
3. Unpack it with a tool that is not the one that made it. Expect one top folder and no backslashes in the stored paths.
4. The contents match what the README and the packaging notes list: the program, licences, README, any bundled third-party files with their licence.
5. Run the program's `--version` and `--help` from a folder outside any repo. The version matches the release.
6. Search the program and every packed file for the builder's user name, home folder and local paths. Expect none.
7. The README inside the download is not older than the release in a way that misleads. Say if it differs from the repo's.

### C. The repo page

1. Visibility is what was intended. Description and topics are set.
2. Only the intended branches exist. The activity record shows no branch deletions or force pushes that lead back to history meant to stay private.
3. The licence is detected and named correctly.
4. Every link in README, CONTRIBUTING, SECURITY and any agreement file resolves: local files exist, in-page anchors match their headings, images load, outside links answer 200.
5. The README's install steps name the real file names and the real commands. Follow them literally.
6. Version strings agree everywhere: the build file, `--version`, the release title, the README.

### D. Community and security

1. Issues and Discussions are on if the docs send people there. Issue templates load.
2. SECURITY.md exists, and private vulnerability reporting is switched on if it says to use it.
3. The contributor agreement and how to sign it are where CONTRIBUTING says.
4. The social preview image is set.

### E. Automated checks

1. The latest run on the released commit is green on every system the README claims.
2. The README does not claim a system or a check that the automated run does not cover.

### F. Claims against evidence

1. Read "what it does" and "known limits". For each claim, find the hand check or test that backs it. Flag any claim with no evidence, and any "not yet checked" line that has since been checked.
2. Flag anything described as working that has only run against a stand-in.

### G. Leak scan of everything public

Search every tracked file, every commit message on public branches, the release notes, and issue and discussion templates for the never-public list from Inputs, plus tokens and keys. Report matches with file and line. An expected match (the public commit email, the repo's own URL) is listed as expected, not hidden.

## Report format

Lead with one line: **Clear**, or **Not clear: N problems**.

Then a table with one row per check: the check, Pass / Fail / Not checked, and the evidence.

Then three short lists:

- **Needs the owner:** each fix that requires a yes, with the exact command or click.
- **Fixed in this run:** only if the owner had already said to fix that kind of thing.
- **What was not checked,** and why.

Write the result to the project's log or board if it has one, signed the way the project signs entries.