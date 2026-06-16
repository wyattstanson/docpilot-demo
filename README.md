# docpilot-demo

A tiny sandbox to watch [DocPilot](https://github.com/wyattstanson/docpilot)
catch stale documentation in CI.

`main` is consistent: the code and docs agree. Open a PR that renames a function
parameter in `src/auth.py` *without* updating `docs/auth.md`, and the DocPilot
GitHub Action will detect the stale section, comment on the PR, and open a fix PR.
