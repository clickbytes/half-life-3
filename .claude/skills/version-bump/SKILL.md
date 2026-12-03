---
name: version-bump
description: Use when closing a version on the branch `next`, including when the user says "zamknij wersję", "podbij wersję", "wydaj to", "zrób release", or when an iteration has just been closed and merged into `next`.
---

# Closing a version

A version number means a change to what a reader is given. Tooling, rules and tasks take none.

1. Be on `next`, with every research branch for this version merged and `python build.py` run after the last merge.
2. Is a version owed? Read *Unreleased* in `CHANGELOG.md`. If it is empty, nothing is owed: stop.
3. Choose the number. **Patch** (`Z`): new results, claims or corrections, the formulation in `HYPOTHESIS.md` unchanged. **Minor** (`Y`): the formulation changed, or a claim it relied on was refuted. `1.0.0` is reserved.
4. `python tools/release.py X.Y.Z`. It moves *Unreleased* under the new heading and sets the version in every file that states it.
5. `python build.py --test`. Never pipe it through a filter.
6. Commit, push `next`, and open the pull request to `main`. The description is the changelog section, led by what was overturned.
7. **Stop there.** A patch may be merged as agreed with the author; a minor release waits for the author's approval. Push no tag: the pipeline sets it when the merge lands.
8. After the merge, confirm that the release exists and that the tag points to the merge commit before reporting publication.
