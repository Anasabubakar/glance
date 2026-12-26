# Troubleshooting Glance

Use this guide when Glance does not start, cannot organise a folder, or produces an unexpected result. Work through the checks in order and change one thing at a time so that you can tell which step helped.

## Before you start

1. Note your Glance version, operating system, and Python version.
2. Confirm that you are using the setup described in the [usage guide](USAGE.md) and, for command line use, the [CLI guide](CLI.md).
3. Try the smallest folder that still shows the problem. A small example is easier to inspect and safer to share in a bug report.
4. Check whether the folder and its files can be read by the account running Glance. If Glance needs to move or rename files, it also needs write access.

## Glance does not start

- Start Glance again from a terminal so that any error message stays visible.
- Confirm that the required Python packages are installed in the same environment that runs Glance.
- If you built Glance yourself, compare your steps with the [building guide](BUILDING.md) and rebuild after pulling the latest changes.
- Remove local configuration changes temporarily, then add them back one at a time. Keep a copy of the original configuration before you edit it.

## Files are not organised as expected

- Check that the source folder is the one you intended and that the files have finished copying or downloading.
- Look for locked files, read only files, and files owned by another user.
- Test with one file whose type Glance already handles well. If that works, add files back in small groups to find the file that triggers the problem.
- Review any rules or settings that affect file types, destinations, or naming before running a large batch.

## Reporting a problem

If the checks above do not help, open an issue and include:

- what you expected to happen and what happened instead;
- the exact steps needed to reproduce the problem;
- your Glance, Python, and operating system versions;
- the full error message, with private paths, names, and keys removed;
- whether the problem also happens with a new, small test folder.

Do not attach private documents to a public issue. A small sample file that shows the same behaviour is usually enough.
