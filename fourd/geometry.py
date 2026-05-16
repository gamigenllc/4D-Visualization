"""4D shapes, described as a list of corner points and the edges between them.

A point in 4D is just 4 numbers: (x, y, z, w). The first three are the
familiar axes; w is the extra fourth direction. We never "see" w directly --
the projection step later turns it into something visible.
"""

import itertools

import numpy as np


def tesseract():
    """Return the vertices and edges of a tesseract (a 4D cube).

    A normal cube has 8 corners: every combination of -1/+1 for (x, y, z).
    A tesseract is the same idea with one more axis, so it has 2**4 = 16
    corners: every combination of -1/+1 for (x, y, z, w).

    Two corners are joined by an edge when they differ in exactly one
    coordinate (move along a single axis). That gives 32 edges.

    Returns:
        vertices: float array of shape (16, 4) -- the corner points.
        edges:    int array of shape (32, 2)  -- pairs of vertex indices.
    """
    vertices = np.array(list(itertools.product((-1.0, 1.0), repeat=4)))

    edges = []
    for i in range(len(vertices)):
        for j in range(i + 1, len(vertices)):
            # count how many of the 4 coordinates differ
            differences = np.count_nonzero(vertices[i] != vertices[j])
            if differences == 1:
                edges.append((i, j))

    return vertices, np.array(edges)
