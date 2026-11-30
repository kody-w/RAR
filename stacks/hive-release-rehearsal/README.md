# Hive release rehearsal (RAR stack, staging)

> Rehearse, on a made-up estate, how one signed registry could pin every file of a Hive release.

A Hive is many repositories. Today the registry can pin one kernel file per release scope. This stack carries a
closed proposal's answer to three questions the registry cannot yet answer, as a rehearsal you can run:

1. **Which exact files make up a release?** One registry entry names a list of every file, each by sha256 and
   length at a fixed commit. A checked copy is exactly those files, or nothing.
2. **Has a member been replaced, and since when?** The estate owner signs an entry that says so.
3. **Which key may speak for the estate on one stream?** The estate owner signs an entry that grants it, from a
   start time.

It is here, marked staging, because that is where a new thing starts. It was first written straight into the
standard ([kody-w/rapp-1#45](https://github.com/kody-w/rapp-1/pull/45), closed 2026-11-30, branch kept). It has
not run on any real estate. The rehearsal signs nothing: every registry in it is an unsigned draft, so a pass is
a rehearsal and never authority.

## Run it (one file, nothing installed)

```
python3 rehearse.py
```

It fetches the proposal's own three files at the pinned commit, refuses them if their sha256 is not the pinned
one, runs the rehearsal in a throwaway folder and prints `43 of 43`.

The design, with the evidence for each decision, is the proposal's REV-17-DESIGN.md at the pinned commit:
<https://github.com/kody-w/rapp-1/blob/9646957221e34b5f86ead92f3688e668d71ba1c0/REV-17-DESIGN.md>

## What stayed on the kept branch, and why

Branch `experimental/rapp1-core-rev17` in kody-w/rapp-1, commit `9646957221e3`. The proposal was 22,244 lines.
This stack brings one small script and points at three files.

| Left there | Why |
|---|---|
| The change to SPEC.md, the IETF draft and the chain frame (seq 17) | The standard has since taken a different revision at that place. Deciding what the standard says is the owner's call, after this has won. |
| `rapp_registry.py` grown from 523 to 1,858 lines | It replaces the standard's own registry reference. This stack runs it where it is, pinned by fingerprint, and copies none of it. |
| 12,420 lines of test vectors and five test files (271 checks on the branch) | They test the edited reference inside the standard's own test run. Run them on the branch: `python3 registry_conformance.py`. |
| New registry entry types | A stack cannot add an entry type to the standard. The rehearsal uses them only inside its made-up estate. |

## Words

Words this stack uses that the standard already has: Hive (rapp-work/1), estate, estate owner, registry and
registry entry type (section 13), release scope and the kernel entry (section 11.1), stream, frame and
`body.pulse` (section 7), rappid and keyless (section 6), door of record (section 10), snapshot.

Words the kept branch uses that are **not** in the rapp/1 vocabulary. This stack does not add them; each needs
the owner's ruling before it is used anywhere new:

| Word on the branch | What it means there |
|---|---|
| LTS | the long-lived release line |
| `release-pin`, `rapp/1-release-manifest` | the entry that names a release, and its list of files |
| release family | the releases that share one release scope |
| `lifecycle` entry, lifecycle notice, superseded, archived, `superseded_by` | the signed note that a member was replaced or put away |
| `stream-signer` | the entry that grants a key one stream |
| declared entry | an entry that carries the owner's own signature |
| channel | the newest release line, beside the long-lived one |
| retention | how long old entries are kept |

## Status

Staging. No real estate, no pull. It moves toward the standard only after real use on more than one install and
a second independent install passing the same check. Until then the standard is unchanged.

Learned from others: Debian's signed Release file lists every package file by hash, and The Update Framework
grants each role its own key. Both took years of use before they were fixed in place; a rehearsal comes first.
