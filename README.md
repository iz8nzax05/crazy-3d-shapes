# Crazy 3D Shapes

Wireframe viewer for 8 geometric shapes, from a plain cube up to a 4D tesseract and a Klein
bottle. Runs entirely in software with a hand-rolled 3D renderer, no graphics libraries, no
pygame transform or matrix helpers — rotation and projection are both written from scratch, axis
by axis, with a straightforward perspective divide to get from 3D space to screen pixels.

The shape set ranges from the straightforward (a standard cube) to the genuinely tricky: the
tesseract is 16 vertices built from every ±1 combination across 4 dimensions, with edges drawn
between any two vertices that differ in exactly one coordinate. The Möbius strip and Klein
bottle both need an actual twisted seam — on the Möbius strip the width index reverses at the
join so the half-twist lines up properly instead of leaving a visible seam. There's also a
dodecahedron and icosahedron built from golden-ratio coordinates, two interlocked tetrahedra, and
a recursive Sierpinski-style pyramid.

Space cycles through shapes (auto-advancing every few seconds unless you grab the rotation
yourself), and it's one file, no dependencies beyond pygame.

```bash
pip install pygame
python crazy_3d_shapes.py
```
