# 4D Visualization

An interactive viewer for a **tesseract** — a four-dimensional cube — written
in Python with [VisPy](https://vispy.org/) for GPU-accelerated rendering.

The shape is rotated through real 4D space, then perspective-projected down
to 3D so it can be drawn. As it spins it appears to turn inside-out, which is
the honest 4D behavior, not a trick.

## The idea in three steps

Going from 4D to your 2D screen happens one dimension at a time:

| Step | File | What happens |
|------|------|--------------|
| 1. Define the shape | `fourd/geometry.py` | A tesseract = 16 corners, 32 edges. |
| 2. Rotate it in 4D | `fourd/rotations.py` | Rotations happen *in a plane*; 4D has 6 planes. |
| 3. Project 4D → 3D | `fourd/projection.py` | Treat the `w` axis as depth (perspective). |
| 4. Draw it | `fourd/app.py` | VisPy renders the 3D result and projects 3D → 2D. |

The one mental leap: a rotation is not "around an axis", it is "inside a
plane". In 3D the leftover axis fools you into thinking otherwise. In 4D
there is no leftover axis, so we name the plane (`xw`, `yw`, ...) directly.

## Setup

You need Python 3.9+. From this folder:

```bash
# 1. create an isolated environment so packages don't pollute your system
python3 -m venv .venv

# 2. activate it
source .venv/bin/activate          # macOS / Linux
# .venv\Scripts\activate           # Windows (PowerShell)

# 3. install the dependencies
pip install -r requirements.txt
```

## Run it

```bash
python main.py
```

A window opens with a rotating tesseract.

| Control | Action |
|---------|--------|
| mouse drag | orbit the 3D camera |
| scroll | zoom in / out |
| space | pause / resume the 4D rotation |
| close window | quit |

The corner dots are colored by their `w` coordinate (red = near in 4D,
blue = far), so you can see the fourth dimension even though it has been
projected away.

## Run the tests

The math (geometry, rotation, projection) is tested separately from the
window, so you can verify it with no display:

```bash
python -m pytest
```

## Troubleshooting

VisPy needs a GUI "backend" to open a window. `requirements.txt` installs
**PyQt5**, which works on most systems. If the window fails to open:

- Try a different backend: `pip install PySide6` or `pip install glfw`.
- On a headless machine (no monitor) the window genuinely cannot open —
  run on a desktop, or use the tests to check the math.

## Where to go next

Once this runs, good next experiments:

- In `fourd/app.py`, change which `PLANES` you rotate in (`"xy"`, `"zw"`, …)
  and watch how the motion differs.
- Add a new shape to `fourd/geometry.py` — e.g. a **5-cell** (the 4D
  tetrahedron) or a **16-cell**.
- Swap the perspective projection in `fourd/projection.py` for an
  *orthographic* one (just drop the `w` column) and compare the look.
