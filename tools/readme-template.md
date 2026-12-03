# Research Boilerplate

<!-- version -->

This is a research compendium. What the project knows is held in records, one file each: claims with their evidence and status, open questions with what would close them, decisions, sources with how far each was read, and outstanding work. Evidence is append-only; a claim changes status and is never reworded to earn one; a wrong claim stays, marked as refuted. Everything on this page below the title is computed from those records.

## State of the records

<!-- status -->

## Latest release

<!-- latest -->

## What to read

| File | What it is |
| --- | --- |
| [`HYPOTHESIS.md`](HYPOTHESIS.md) | the current formulation: what is proposed, what is assumed, what would refute it |
| [`build/paper.md`](build/paper.md) | the paper, assembled from `manuscript/` and the records |
| [`build/BRIEF.md`](build/BRIEF.md) | the whole state on one page, leading with what was overturned. Start here to review or to resume |
| [`claims/`](claims/README.md) | every claim with its type, status and evidence |
| [`OPEN_QUESTIONS.md`](OPEN_QUESTIONS.md) | where the thinking forks, and what would close each fork |
| [`TODO.md`](TODO.md) | outstanding work: what needs work, a decision, or an answer from outside |
| [`analysis/README.md`](analysis/README.md) | how to reproduce each number |
| [`CHANGELOG.md`](CHANGELOG.md) | what changed by version, and which way each change cut |

## Working here

```sh
python init.py              # once per clone: installs the commit gate and validates
python research.py stat     # the state in counts
python build.py --check     # before a commit
python build.py --test      # before a version
```

Nothing needs installing: the framework runs on the Python standard library, 3.10 or later. Anyone, human or agent, who changes anything here reads [`AGENTS.md`](AGENTS.md) first. The reasons for the rules are in [`docs/FRAMEWORK.md`](docs/FRAMEWORK.md).

## Citing and licence

[`CITATION.cff`](CITATION.cff). Cite the tag you read. Text is under CC BY 4.0 and code under MIT; both texts are in [`LICENSES/`](LICENSES/).
