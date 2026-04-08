# Crazy 3D Shapes

Wireframe viewer for 8 geometric shapes — from a cube to a 4D tesseract to a Klein bottle. Runs entirely in software with a hand-rolled 3D renderer, no graphics libraries.

---

## Shapes

| Shape | Notes |
|---|---|
| Cube | Standard 8-vertex wireframe |
| Tesseract | 4D hypercube projected to 3D — 16 vertices, edges computed by differing exactly one 4D coordinate |
| Dodecahedron | 20 vertices from golden ratio coordinates, edges detected by distance |
| Icosahedron | 12 vertices from three orthogonal golden rectangles |
| Stella Octangula | Two interlocked tetrahedra (compound solid) |
| Klein Bottle | Figure-8 immersion — two halves with separate parametric equations, joins at seam |
| Möbius Strip | Proper twisted seam — at the join, the width index reverses |
| Fractal Pyramid | Recursive Sierpinski-style pyramid, 3 levels deep |

---

## How the renderer works

No pygame transform or matrix libraries — the 3D math is written from scratch.

**Rotation** — three sequential axis rotations applied per vertex each frame:
```
# X axis
y1 = y*cos(ax) - z*sin(ax)
z1 = y*sin(ax) + z*cos(ax)
# Y axis, then Z axis...
```

**Projection** — simple perspective divide:
```
factor = scale / (distance - z)
x_screen = x * factor + width/2
y_screen = y * factor + height/2
```

**Tesseract construction** — 16 vertices from all ±1 combinations across 4 dimensions. Two vertices connect if they differ in exactly one coordinate:
```python
if diff_count == 1:
    edges.append((i, j))
```

**Möbius seam** — at the final segment, the width index is reversed to create the half-twist:
```python
if next_i == 0:  # at the seam
    twisted_j = (width_segments - 1) - j
```

---

## Controls

| Key | Action |
|---|---|
| `Space` | Next shape |
| Arrow keys | Manual rotation |
| `A` | Toggle auto-advance (3s per shape) |
| `R` | Reset rotation + resume auto-rotate |
| `Esc` | Quit |

Manual rotation disables auto-rotate. `R` brings it back.

---

## Running it

```bash
pip install pygame
python crazy_3d_shapes.py
```

**563 lines**, single file.
