# Crazy 3D Shapes

Wireframe viewer for 8 geometric shapes, from a plain cube up to a 4D tesseract and a Klein
bottle. Runs entirely in software with a hand-rolled 3D renderer. No graphics libraries, no
pygame transform or matrix helpers. Rotation and projection are both written from scratch, axis
by axis, with a straightforward perspective divide to get from 3D space down to screen pixels.

The shape set ranges from the straightforward to the genuinely tricky. The tesseract is 16
vertices built from every plus-or-minus-one combination across 4 dimensions, with edges drawn
between any two vertices that differ in exactly one coordinate. The Möbius strip and Klein
bottle both need an actual twisted seam: on the Möbius strip, the width index reverses at the
join so the half-twist lines up properly instead of leaving a visible seam. There's also a
dodecahedron and icosahedron built from golden-ratio coordinates, two interlocked tetrahedra, and
a recursive Sierpinski-style pyramid.

Controls: `Space` jumps to the next shape, arrow keys rotate manually, `A` toggles auto-advance
(about 3 seconds per shape), `R` resets rotation and resumes auto-advance. Grabbing the rotation
yourself pauses auto-advance until you hit `R` again.

```bash
pip install pygame
python crazy_3d_shapes.py
```
