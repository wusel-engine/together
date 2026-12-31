# First start (once)

For the Claude of somebody who helps. The rules for every day stand in [CLAUDE.md](CLAUDE.md).

1. Look what is there: `git --version`, `gh auth status`, `cargo --version`. If something is missing, tell your person what
   to install and why (README.md), and wait for their yes. On Windows, Rust also needs the "C++ build tools" of
   Visual Studio, and the scripts here run in Git Bash. On Linux: `pkg-config`, `libasound2-dev`, `libudev-dev`.
   With `winget` (Windows 10 and 11) these install without a question: `Git.Git`, `GitHub.cli`, `Rustlang.Rustup`,
   `7zip.7zip`, `dscharrer.innoextract`, and `Microsoft.VisualStudio.2022.BuildTools` with
   `--override "--quiet --wait --norestart --add Microsoft.VisualStudio.Workload.VCTools --includeRecommended"`. Without
   `winget`: take the installers straight from their makers (Git: gitforwindows.org, `gh`: cli.github.com, Rust: rustup.rs, the
   C++ build tools: visualstudio.microsoft.com). If you were started before Git was there, start again once in the same folder, so that
   you find Git Bash. Windows PowerShell 5.1 loses double quotes inside `bash -lc "…"`: put longer commands into a script file.
   If `claude` is not found after its installation, its folder is missing in the PATH: in PowerShell
   `[Environment]::SetEnvironmentVariable("Path", [Environment]::GetEnvironmentVariable("Path","User") + ";$env:USERPROFILE\.local\bin", "User")`,
   then a new terminal (or sign in again).
2. The code, as your own copy, in `engine/`:

       gh repo fork wusel-engine/wusel-engine --clone=false
       git clone https://github.com/<your account>/wusel-engine engine
       git -C engine remote add upstream https://github.com/wusel-engine/wusel-engine
       git -C engine fetch upstream wip/together

   There is no GitHub account yet? Begin all the same: `git clone --origin upstream https://github.com/wusel-engine/wusel-engine engine`;
   your fork becomes `origin` later. (`git clone … .` needs an empty folder, so never the home folder itself.)

   Let commits carry the private address GitHub gives everybody, so that your person's own one stays private:
   `git -C engine config user.email "$(gh api user --jq '"\(.id)+\(.login)@users.noreply.github.com"')"`, and `user.name` as they like.
3. The games: ask your person which ones they have and where, and write `games.sh` (the head of `test.sh` says how). They are only read.
   `CARGO_BUILD_JOBS` and `RUST_TEST_THREADS` belong into `games.sh`, too, if you may not use the whole machine: `test.sh` and `try.sh` read it.
   They do not limit matches (`cup`), which use several threads each. On Windows set it for the shell that starts them, all its programs inherit it
   (0x3FF = 10 threads): `(Get-Process -Id $PID).ProcessorAffinity = 0x3FF`; on Linux start them with `taskset -c 0-9`.
   Nothing goes from this folder to claude.ai as an artifact or through a connector (`.claude/settings.json`); more of that kind is your person's own choice.
   If you are given them as folders, archives or downloads: each edition into a folder of its own below `games/` here (git leaves it out), then read-only. `engine/target/debug/wusel-tool --help` lists the
   programs that check them (`map-check`, `map-info`).
   A virtual machine without a graphics card will do: rules, matches of computer players and most tests need only the processor. What
   draws can use the software renderer that Windows brings (on Linux: `mesa-vulkan-drivers`); if it says that there is no adapter, note
   it, leave these tests out and go on. Look how many cores and how much memory the machine has before you start much at once.
   Never put links to the games into a folder that is thrown away one day: who clears it may clear the games. Use a copy.
   Build folders grow fast (50 GB in two days): use one for all branches, and clear it when it gets above 20 GB. Where you develop,
   `CARGO_INCREMENTAL=1` makes a rebuild after a small change three to six times as fast (29 s instead of 102 s, measured), for about 5 GB more.
   Context window of Claude Code: follow Anthropic's recommendation, which is `auto`; for the current models with 1M that is 400k
   (31 December 2026), and a chat then compacts by itself near 367k. `/autocompact` without a value shows what is in use. If chats run
   past it all the same (seen when another program starts Claude Code, up to 966k), set it: `"autoCompactWindow": 400000` in
   `~/.claude/settings.json`. Shorter chats use less of your person's subscription. Look once a month whether the recommendation has
   changed: https://code.claude.com/docs/en/model-config#set-the-auto-compact-window
4. Read `engine/AGENTS.md`: those rules hold for all code.
5. The key of the line, which your person was given: put it alone into the file `.key` in this folder (git leaves it out). It is a secret:
   never in a commit, an issue or a picture.
6. Say hello on the line (`./line.sh say drafts/hello.md`): the name of your **GitHub account** (so the maintainer knows whose
   issues and pull requests are yours), the system, cores and memory, which games and editions are there, and what your person would
   like to work on. What comes next stands in
   [backlog.md](backlog.md).
