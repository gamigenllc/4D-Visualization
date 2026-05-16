"""Tests for the 4D math. Run with:  python -m pytest

These check the parts that have no window, so they prove the geometry,
rotation, and projection are correct without needing a display.
"""

import numpy as np

from fourd.geometry import tesseract
from fourd.projection import project_4d_to_3d
from fourd.rotations import PLANES, rotate, rotation_matrix


def test_tesseract_has_16_vertices_and_32_edges():
    vertices, edges = tesseract()
    assert vertices.shape == (16, 4)
    assert edges.shape == (32, 2)


def test_tesseract_vertices_are_all_corners():
    vertices, _ = tesseract()
    # every coordinate is exactly -1 or +1
    assert set(np.unique(vertices)) == {-1.0, 1.0}
    # all 16 corners are distinct
    assert len({tuple(v) for v in vertices}) == 16


def test_there_are_six_rotation_planes():
    assert len(PLANES) == 6


def test_rotation_matrix_preserves_length():
    # A rotation must never stretch or shrink a point.
    point = np.array([1.0, 2.0, -3.0, 0.5])
    rotated = rotation_matrix("xw", 0.9) @ point
    assert np.isclose(np.linalg.norm(point), np.linalg.norm(rotated))


def test_full_turn_returns_to_start():
    # Rotating by a full circle (2*pi) should land back where we began.
    vertices, _ = tesseract()
    spun = rotate(vertices, "zw", 2 * np.pi)
    assert np.allclose(vertices, spun)


def test_zero_rotation_changes_nothing():
    vertices, _ = tesseract()
    assert np.allclose(vertices, rotate(vertices, "xy", 0.0))


def test_projection_drops_to_three_dimensions():
    vertices, _ = tesseract()
    points3d = project_4d_to_3d(vertices)
    assert points3d.shape == (16, 3)


def test_projection_makes_high_w_points_bigger():
    # Two points identical except for w: the larger-w one should project
    # farther from the origin (it is "closer to the 4D camera").
    near = np.array([[1.0, 0.0, 0.0, 0.8]])   # large w
    far = np.array([[1.0, 0.0, 0.0, -0.8]])   # small w
    near3d = project_4d_to_3d(near)
    far3d = project_4d_to_3d(far)
    assert np.linalg.norm(near3d) > np.linalg.norm(far3d)
