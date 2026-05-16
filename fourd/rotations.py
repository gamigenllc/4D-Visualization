"""Rotating points in 4D.

Key idea that trips most people up: a rotation does not happen "around an
axis". It happens *inside a plane*. In 3D we say "rotate around the z-axis",
but what actually spins is the x-y plane -- the z-axis just happens to be
the only direction left over.

In 4D there is no leftover single axis, so we always name the plane directly.
With 4 axes (x, y, z, w) there are 6 possible planes -- one for each pair.
"""

import numpy as np

# Each plane is the pair of axis indices it spins. x=0, y=1, z=2, w=3.
PLANES = {
    "xy": (0, 1),
    "xz": (0, 2),
    "xw": (0, 3),
    "yz": (1, 2),
    "yw": (1, 3),
    "zw": (2, 3),
}


def rotation_matrix(plane, angle):
    """Build a 4x4 matrix that rotates points within one plane.

    Args:
        plane: a key from PLANES ("xy", "xw", ...) or a tuple of two axis
               indices like (0, 3).
        angle: rotation amount in radians.

    Returns:
        A 4x4 numpy array. Multiply your points by it to rotate them.
    """
    i, j = PLANES[plane] if isinstance(plane, str) else plane

    matrix = np.eye(4)  # start from "do nothing", then edit 4 entries
    cos, sin = np.cos(angle), np.sin(angle)
    matrix[i, i] = cos
    matrix[j, j] = cos
    matrix[i, j] = -sin
    matrix[j, i] = sin
    return matrix


def rotate(points, plane, angle):
    """Rotate an array of 4D points within the given plane.

    Args:
        points: array of shape (N, 4).
        plane:  a PLANES key or a tuple of two axis indices.
        angle:  rotation amount in radians.

    Returns:
        A new (N, 4) array of rotated points.
    """
    matrix = rotation_matrix(plane, angle)
    # Each row of `points` is one point. `matrix @ point` rotates a single
    # column vector; doing `points @ matrix.T` applies it to every row at once.
    return np.asarray(points, dtype=float) @ matrix.T
