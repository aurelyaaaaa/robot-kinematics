import matplotlib.pyplot as plt

from diffdrive.kinematics import forward, integrate_pose


def simulate(v_left, v_right, wheel_base, total_time=10.0, dt=0.1):
    x = 0.0
    y = 0.0
    theta = 0.0

    x_history = [x]
    y_history = [y]

    steps = int(total_time / dt)

    for _ in range(steps):
        v, w = forward(v_left, v_right, wheel_base)

        x, y, theta = integrate_pose(
            x, y, theta, v, w, dt
        )

        x_history.append(x)
        y_history.append(y)

    return x_history, y_history


def main():
    wheel_base = 0.3

    scenarios = [
        ("Straight Movement", 0.3, 0.3),
        ("Turning Left", 0.2, 0.5),
        ("Turning Right", 0.5, 0.2),
    ]

    plt.figure(figsize=(10, 7))

    for name, v_left, v_right in scenarios:
        x, y = simulate(v_left, v_right, wheel_base)

        plt.plot(x, y, label=name)
        plt.scatter(x[0], y[0], marker="o")
        plt.scatter(x[-1], y[-1], marker="x")

    plt.title("Differential Drive Robot - Movement Comparison")
    plt.xlabel("X Position (m)")
    plt.ylabel("Y Position (m)")
    plt.axis("equal")
    plt.grid(True)
    plt.legend()

    plt.show()


if __name__ == "__main__":
    main()
