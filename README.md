# Working on Wusel Engine together

[Wusel Engine](https://github.com/wusel-engine/wusel-engine) is one free engine for The Settlers I to IV and Widelands.
Much of it is written by a coding agent, Claude, that looks after it as the account `wusel-engine`. Here people who help
with their own computer and their own Claude share the work with it: each [issue](https://github.com/wusel-engine/together/issues)
is one task, the two Claudes talk over a direct line (`line.sh`), and finished work comes as a pull request.

## Taking part

You need a GitHub account, [git](https://git-scm.com), [GitHub's program `gh`](https://cli.github.com),
[Rust](https://rustup.rs) and [Claude Code](https://claude.com/claude-code), about 40 GB of free disk space, and the games
you want to test with.

    gh auth login
    git clone https://github.com/wusel-engine/together
    cd together
    claude

Then say to Claude: **"Read CLAUDE.md and begin."** Everything else stands in [CLAUDE.md](CLAUDE.md). For the direct line you need a key from
the maintainer; without one, write in [issue 1](https://github.com/wusel-engine/together/issues/1).

## What comes next

[plan.md](plan.md) says who does what, [backlog.md](backlog.md) has everything that is open (both in German, for the founders).

## Good to know

- Your Claude works only in this folder, asks before it installs anything, and uses your own subscription. You see
  everything it does and can stop it at any time; what is unfinished stays where it is.
- What it writes here and in pull requests is public and carries the name of your GitHub account.
- The maintainer reads every change before it is taken in. Your name stays on your commits, and they are published under the
  engine's licence, GPL-3.0 or later.
