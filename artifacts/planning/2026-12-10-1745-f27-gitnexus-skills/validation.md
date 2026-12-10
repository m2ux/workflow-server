# F27 Validation

Tested revision: `3a7e80306ff4895424d1c3d8a8dacd1060121486` on `f27-gitnexus-skills`, cut from `workspace` at `78805b633`. Every check runs under the workspace sandbox with no network.

## T1

`git ls-tree -r --name-only HEAD skills/gitnexus` lists no file.

Result: ✓.

## T2

With a link at `skills/gitnexus` to a GitNexus checkout's plugin skills, `git check-ignore -v skills/gitnexus` names `.gitignore:8:/skills/gitnexus`, `git status --porcelain --ignored skills/` reports it ignored (`!!`), and `git status --porcelain` is empty. With a folder there holding a copied `gitnexus-cli/SKILL.md` instead, `git check-ignore -v` names the same rule for the file and `git status` reports the folder ignored. The link and the folder were removed after each check.

Result: ✓.

## T3

`skills/scripts/check_skill_files.py skills`, on the base and on the tested revision: 91 files with 65 findings before, 85 files with 25 after. The 40 findings removed all belonged to `skills/gitnexus`; the remaining 25 are identical in both runs. [Base](check-base.txt), [tested revision](check-head.txt). `python3 -m pytest skills/test/test_check_skill_files.py`: 319 passed. The workspace branch runs no CI workflow; these are the checks it carries for skills.

Result: ✓.
