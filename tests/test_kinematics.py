import math

from diffdrive.kinematics import forward, integrate_pose


def test_forward_straight():
    v, w = forward(0.5, 0.5, 0.3)

    assert math.isclose(v, 0.5)
    assert math.isclose(w, 0.0)


def test_forward_turning():
    v, w = forward(0.2, 0.4, 0.3)

    assert math.isclose(v, 0.3)
    assert math.isclose(w, 0.6666666667)


def test_integrate_pose_straight():
    x, y, theta = integrate_pose(0, 0, 0, 0.5, 0, 2)

    assert math.isclose(x, 1.0)
    assert math.isclose(y, 0.0)
    assert math.isclose(theta, 0.0)


def test_integrate_pose_turning():
    x, y, theta = integrate_pose(0, 0, 0, 0.5, 1.0, 1.0)

    assert math.isclose(x, 0.5)
    assert math.isclose(y, 0.0)
    assert math.isclose(theta, 1.0)
