# Tile lineage (RAR stack, staging)

> A tile that remembers every frame and every lens it was made from, so anyone can make it again and get the same bytes.

rapp-layer/1 already has one lens and one chain of tiles on one device. This stack carries the wider idea from a
closed proposal to the standard: a tile made from several frames, a tile made from another tile, one frame read
through many lenses, and many tiles brought back into one, with the whole lineage kept and checked.

It is here, marked staging, because that is where a new thing starts. It was first written straight into the
standard ([kody-w/rapp-1#25](https://github.com/kody-w/rapp-1/pull/25), closed 2026-11-30, branch kept). It has
not run on any install yet.

## What it says, in short

- A lens is one signed frame. It never changes. A tile names its lens by that frame's wave address, never by a
  name or a place.
- A tile lists the exact frames it was made from, in order, and the first frames all of them came from.
  No frame it was made from is ever changed.
- A tile carries a count of how many lens passes deep it is. The count cannot be lowered, left out or reset.
- Everything that could change the result (a seed, a clock reading, a setting) is written into the tile.
  A checker runs the lens again from those values and refuses the tile unless the bytes match.
- When tiles from different streams are brought into one, the order is the standard's cross-stream order
  (ascending `utc`, then frame hash), so two machines agree.
- A result that has not been appended as a frame may be looked at, and may not be used to authorise anything.

The full text is section 7.7 of the proposal's SPEC.md, read it at the pinned commit:
<https://github.com/kody-w/rapp-1/blob/5384d2127c68edc4607d3617fd9dcf507ed6b9e0/SPEC.md>

## Check it (one file, nothing installed)

```
python3 check_tiles.py
```

It fetches the proposal's own two files at the pinned commit, refuses them if their sha256 is not the pinned
one, runs them in a throwaway folder and prints `49 of 49`. The files it runs also look at one public frame on
the internet; that look does not count toward the result.

## What stayed on the kept branch, and why

Branch `copilot/rapp-tile-lineage` in kody-w/rapp-1, commit `5384d2127c68`.

| Left there | Why |
|---|---|
| The change to SPEC.md and its chain frame (seq 15) | The standard has since taken a different revision at that place. Deciding what the standard says is the owner's call, after this has won. |
| About 1,300 lines added inside the reference `rapp.py`, and 2,000 inside `conformance.py` | They are written as edits to the standard's own files. This stack runs them where they are, pinned by fingerprint, and copies none of them. |
| Four new kinds registered in the standard | A stack cannot register a kind in the standard. An install that tries this registers them in its own registry (SPEC section 13.3, EXTENDING.md). |

## Words

Words this stack uses that the standard already has: lens, tile and replay (rapp-layer/1), lineage (section 9.4),
frame, stream, kind, genesis and re-genesis (section 7), particle and wave (section 5), the cross-stream order
(section 7.4), registry (section 13).

Words the kept branch uses that are **not** in the rapp/1 vocabulary. This stack does not add them; each needs
the owner's ruling before it is used anywhere new:

| Word on the branch | What it means there |
|---|---|
| crack, `crack_id`, `rapp-crack/1` | one run of a lens over its frames, and its fingerprint |
| worn frame | another name for a tile |
| fresh, source or clean frame | a frame that is not a lens or a tile |
| generation | the count of lens passes |
| facet, `tile_index`, `tile_count` | one of several tiles made by a single run |
| sibling tiles | tiles that share a frame they were made from |
| era | the genesis a frame descends from |
| `root_sources` | the first frames a tile came from |
| Dream-Caught | brought into one tile using the cross-stream order |
| `body.lens`, `body.tile`, `memory.tile`, `swarm.tile`, `rapp-lens/1`, `rapp-tile/1` | the kinds and payload names |

## Status

Staging. No install, no pull. It moves toward the standard only after real use on more than one install and a
second independent install passing the same check. Until then the standard is unchanged.

Learned from others: Linux keeps new drivers in a staging tree, and Rust keeps a new feature behind a gate on
nightly, until use has proved them. A feature written straight into the standard has to be pulled back out.
