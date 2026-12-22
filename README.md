# Differential Drive Kinematics

Library Python sederhana untuk perhitungan kinematika robot differential drive.

Project ini menyediakan fungsi untuk menghitung kecepatan roda, kecepatan robot, memperbarui posisi robot, serta membatasi kecepatan roda. Project ini juga dilengkapi simulasi visualisasi pergerakan robot menggunakan Matplotlib.

## Features

- **Forward Kinematics**: Menghitung kecepatan linear dan sudut robot berdasarkan kecepatan roda kiri dan kanan.
- **Inverse Kinematics**: Menghitung kecepatan roda berdasarkan kecepatan linear dan sudut robot.
- **Pose Integration**: Memperbarui posisi dan orientasi robot menggunakan integrasi Euler.
- **Wheel Speed Saturation**: Membatasi kecepatan roda secara proporsional agar tidak melebihi batas maksimum.
- **Input Validation**: Memastikan nilai wheel base dan batas kecepatan memiliki nilai yang valid.
- **Robot Simulation**: Memvisualisasikan pergerakan robot menggunakan Matplotlib dengan tiga kondisi, yaitu bergerak lurus, berbelok ke kiri, dan berbelok ke kanan.

## Project Structure

```text
robot-kinematics/
├── .github/
│   └── workflows/
│       └── ci.yml
├── diffdrive/
│   ├── __init__.py
│   └── kinematics.py
├── examples/
│   └── simulate_robot.py
├── tests/
│   └── test_kinematics.py
├── .gitignore
├── pyproject.toml
├── README.md
└── requirements-dev.txt
```

## Installation

Clone this repository:

```bash
git clone https://github.com/aurelyaaaaa/robot-kinematics.git
cd robot-kinematics
```

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

## Testing

Run unit tests:

```bash
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -m pytest -v
```

Run code quality checks:

```bash
ruff check .
```

## Robot Simulation

Run the simulation:

```bash
python -m examples.simulate_robot
```

The simulation compares three robot movement conditions:

1. **Straight Movement**: Both wheels move at the same speed.
2. **Turning Left**: The right wheel moves faster than the left wheel.
3. **Turning Right**: The left wheel moves faster than the right wheel.

The robot trajectories are visualized using Matplotlib.

## Continuous Integration

This project uses GitHub Actions to automatically run unit tests and code quality checks whenever changes are pushed to the main branch or a pull request is created.

## Contributors

- Member A: Forward Kinematics and Pose Integration
- Member B: Inverse Kinematics
- Member C: Wheel Speed Saturation
