import math

import pytest

from diffdrive.kinematics import (
    forward,
    integrate_pose,
    inverse,
    odometry_from_ticks,
    saturate_wheel_speeds,
)

# =========================
# FORWARD KINEMATICS
# =========================

def test_forward_straight():
    v, w = forward(0.5, 0.5, 0.3)

    assert math.isclose(v, 0.5)
    assert math.isclose(w, 0.0)


def test_forward_turning():
    v, w = forward(0.2, 0.4, 0.3)

    assert math.isclose(v, 0.3)
    assert math.isclose(w, 0.6666666667)


def test_forward_invalid_wheel_base():
    with pytest.raises(ValueError):
        forward(0.5, 0.5, 0)


# =========================
# INVERSE KINEMATICS
# =========================

def test_inverse_straight():
    v_left, v_right = inverse(0.5, 0.0, 0.3)

    assert math.isclose(v_left, 0.5)
    assert math.isclose(v_right, 0.5)


def test_inverse_turning():
    v_left, v_right = inverse(0.3, 0.6666666667, 0.3)

    assert math.isclose(v_left, 0.2)
    assert math.isclose(v_right, 0.4)


def test_inverse_invalid_wheel_base():
    with pytest.raises(ValueError):
        inverse(0.5, 0.2, -0.3)


def test_inverse_rotation_in_place():
    v_left, v_right = inverse(0.0, 1.0, 0.3)

    assert math.isclose(v_left, -0.15)
    assert math.isclose(v_right, 0.15)


# =========================
# POSE INTEGRATION
# =========================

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


# =========================
# WHEEL SPEED SATURATION
# =========================

def test_saturate_wheel_speeds_within_limit():
    v_left, v_right = saturate_wheel_speeds(1.0, 2.0, 3.0)

    assert math.isclose(v_left, 1.0)
    assert math.isclose(v_right, 2.0)


def test_saturate_wheel_speeds_exceed_limit():
    v_left, v_right = saturate_wheel_speeds(2.0, 4.0, 3.0)

    assert math.isclose(v_left, 1.5)
    assert math.isclose(v_right, 3.0)


def test_saturate_invalid_max_speed():
    with pytest.raises(ValueError):
        saturate_wheel_speeds(2.0, 4.0, 0)


def test_saturate_wheel_speeds_negative():
    v_left, v_right = saturate_wheel_speeds(-4.0, -2.0, 3.0)

    assert math.isclose(v_left, -3.0)
    assert math.isclose(v_right, -1.5)


# =========================
# ODOMETRY FROM ENCODER TICKS
# =========================

def test_odometry_straight():
    delta_s, delta_theta = odometry_from_ticks(
        100, 100, 100, 0.05, 0.3
    )

    assert math.isclose(delta_s, 2.0 * math.pi * 0.05)
    assert math.isclose(delta_theta, 0.0)


def test_odometry_turning():
    delta_s, delta_theta = odometry_from_ticks(
        50, 100, 100, 0.05, 0.3
    )

    distance_left = 2.0 * math.pi * 0.05 * 50 / 100
    distance_right = 2.0 * math.pi * 0.05 * 100 / 100

    assert math.isclose(
        delta_s,
        (distance_left + distance_right) / 2.0,
    )

    assert math.isclose(
        delta_theta,
        (distance_right - distance_left) / 0.3,
    )
