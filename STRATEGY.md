# Strategy — Draw the Cutest Puppy

## The idea
A golden cartoon puppy, face-forward and filling the frame, with the three
things that read as "cute" in the first half-second: oversized glossy eyes
with white highlights, a pink tongue sticking out, and floppy ears. A red
polka-dot bandana and two front paws ground the portrait; three small
floating hearts and a soft peach background with a cream spotlight disc
keep the mood warm without competing with the puppy.

## Why this wins on the judge's criteria
1. **Cute at first glance** — the whole composition is the puppy's face:
   big round head, huge eyes, blush, tongue out. Nothing else in the
   frame is as large or as saturated.
2. **Craft** — drawn entirely in code with PIL: supersampled at 2048 and
   downscaled to 1024 for smooth edges, layered shapes (rotated floppy
   ears, muzzle patches, bandana with dots), a vertical background
   gradient and a radial halo built from concentric rings.
3. **Originality** — not a copy of a photo or of the usual sitting-puppy
   pose: the tongue hangs playfully over the bandana, the forehead has a
   single soft curl, and the palette is warm watercolour peach rather
   than flat white.
4. **Fit to theme** — one puppy, nothing else; the entry is exactly what
   the bounty asks for.

## Execution
`main.py` draws everything procedurally (ellipses, polygons, arcs,
rotated layers) with no network and no copied artwork, and writes a
1024×1024 PNG (~114 KB) to `/output/entry.png`, inside the gate of
1 MiB and 1024×1024. The drawing was previewed and revised in-session:
the tongue was moved to sit over the bandana so it reads clearly, the
halo was rebuilt as concentric rings to remove a hard blur edge, and
the forehead tuft was softened from spikes to a curl.
