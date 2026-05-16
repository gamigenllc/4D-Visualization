"""Flattening 4D down to 3D so we can actually draw it.

A screen is 2D. A 3D scene gets onto it by perspective projection: things
farther away look smaller. We do the exact same trick one dimension up --
to turn a 4D point into a 3D point, we treat the w-axis as "depth".

Imagine a camera floating on the w-axis at w = +distance, looking back
toward the origin. A point with large w is near the camera and gets scaled
up; a point with small (or negative) w is far away and shrinks. After this
step the points are ordinary 3D and VisPy's normal camera handles 3D -> 2D.
"""

import numpy as np


def project_4d_to_3d(points, distance=3.0):
    """Perspective-project 4D points to 3D.

    Args:
        points:   array of shape (N, 4).
        distance: how far the 4D "camera" sits along the w-axis. It must be
                  larger than any w value in the data, otherwise a point
                  would be exactly at the camera (division by zero).

    Returns:
        A (N, 3) array of projected 3D points.
    """
    points = np.asarray(points, dtype=float)
    w = points[:, 3]

    # The scale factor: w == distance would be infinitely big (at the
    # camera); w == 0 leaves the point unchanged; negative w shrinks it.
    factor = distance / (distance - w)

    # Keep x, y, z; drop w; scale everything by the perspective factor.
    # factor[:, None] reshapes (N,) -> (N, 1) so it multiplies row-wise.
    return points[:, :3] * factor[:, None]
