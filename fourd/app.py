"""The on-screen viewer: a tesseract that continuously rotates through 4D.

This ties the other three modules together inside a VisPy window:
    geometry   -> the 16 corners and 32 edges to draw
    rotations  -> spin them through 4D, a little more each frame
    projection -> flatten the spun 4D points to 3D

VisPy then draws the 3D result and lets you orbit it with the mouse.
Note the two cameras involved: our projection.py is the *4D* camera, while
VisPy's TurntableCamera below is the ordinary *3D* camera you drag with the
mouse. Dragging only moves the 3D one -- the 4D spin is the animation.
"""

import numpy as np
from vispy import app, scene

from .geometry import tesseract
from .projection import project_4d_to_3d
from .rotations import rotate


class TesseractViewer:
    """A window showing one rotating tesseract."""

    def __init__(self):
        self.vertices4d, self.edges = tesseract()
        self.angle = 0.0
        self.paused = False

        # The window and a 3D view inside it.
        self.canvas = scene.SceneCanvas(
            keys="interactive", bgcolor="#101018", size=(800, 800), show=True
        )
        self.view = self.canvas.central_widget.add_view()
        self.view.camera = scene.cameras.TurntableCamera(fov=45, distance=10)

        # One Line visual draws all 32 edges. `connect` is the (32, 2) array
        # of vertex-index pairs; VisPy draws a segment for each pair.
        self.line = scene.Line(
            pos=np.zeros((16, 3)),
            connect=self.edges,
            color="#33ccff",
            width=2,
            antialias=True,
            parent=self.view.scene,
        )
        # Dots on the corners, colored by w so the 4th dimension is visible.
        self.markers = scene.Markers(parent=self.view.scene)

        self.canvas.events.key_press.connect(self._on_key)

        # Call _on_frame ~60 times a second to animate.
        self.timer = app.Timer(interval=1 / 60, connect=self._on_frame, start=True)

        self._update_geometry()  # draw the first frame immediately

    def _on_key(self, event):
        """Space pauses/resumes the 4D rotation."""
        if event.key.name == "Space":
            self.paused = not self.paused

    def _on_frame(self, event):
        """Advance the rotation by one step, then redraw."""
        if self.paused:
            return
        self.angle += 0.012
        self._update_geometry()

    def _update_geometry(self):
        """Rotate in 4D, project to 3D, and push the result to the visuals."""
        # Rotate in two w-involving planes at slightly different speeds. Both
        # touch the w-axis, so corners genuinely swap in and out of the 4th
        # dimension -- that is the "turning inside out" look of a tesseract.
        spun = rotate(self.vertices4d, "xw", self.angle)
        spun = rotate(spun, "yw", self.angle * 0.6)

        points3d = project_4d_to_3d(spun)
        self.line.set_data(pos=points3d)

        # Map each corner's w value to a color: near w -> red, far w -> blue.
        w = spun[:, 3]
        spread = np.ptp(w) or 1.0  # avoid divide-by-zero if all w are equal
        t = (w - w.min()) / spread
        colors = np.column_stack([t, 0.35 * np.ones_like(t), 1.0 - t, np.ones_like(t)])
        self.markers.set_data(points3d, face_color=colors, size=12, edge_width=0)

    def run(self):
        """Open the window and start the event loop (blocks until closed)."""
        app.run()
