"""Kinematika robot differential drive."""

import math


def forward(
    v_left: float,
    v_right: float,
    wheel_base: float,
) -> tuple[float, float]:
    """Mengubah kecepatan roda menjadi kecepatan linear dan sudut robot."""
    v = (v_right + v_left) / 2.0
    w = (v_right - v_left) / wheel_base
    return v, w
def inverse(
    v: float,
    w: float,
    wheel_base: float,
) -> tuple[float, float]:
    """Mengubah kecepatan linear dan sudut menjadi kecepatan roda."""
    v_left = v - (w * wheel_base / 2.0)
    v_right = v + (w * wheel_base / 2.0)

    return v_left, v_right

def integrate_pose(
    x: float,
    y: float,
    theta: float,
    v: float,
    w: float,
    dt: float,
) -> tuple[float, float, float]:
    """Memperbarui posisi robot menggunakan integrasi Euler."""
    x += v * math.cos(theta) * dt
    y += v * math.sin(theta) * dt
    theta += w * dt

    return x, y, theta

def saturate_wheel_speeds(
    v_left: float,
    v_right: float,
    max_speed: float,
) -> tuple[float, float]:
    """Membatasi kecepatan roda secara proporsional."""
    max_wheel_speed = max(abs(v_left), abs(v_right))

    if max_wheel_speed > max_speed:
        scale = max_speed / max_wheel_speed
        v_left *= scale
        v_right *= scale

    return v_left, v_right
