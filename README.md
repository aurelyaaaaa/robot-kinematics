# Differential Drive Kinematics

Library Python sederhana untuk perhitungan kinematika robot differential drive.

## Features

- **Forward Kinematics**: Menghitung kecepatan linear dan sudut robot berdasarkan kecepatan roda.
- **Inverse Kinematics**: Menghitung kecepatan roda berdasarkan kecepatan linear dan sudut robot.
- **Pose Integration**: Memperbarui posisi dan orientasi robot menggunakan integrasi Euler.
- **Wheel Speed Saturation**: Membatasi kecepatan roda secara proporsional agar tidak melebihi batas maksimum.
- **Input Validation**: Memastikan nilai wheel base dan batas kecepatan memiliki nilai yang valid.

## Project Structure

- `diffdrive/`: Source code library.
- `tests/`: Unit testing.
- `.github/workflows/`: GitHub Actions untuk Continuous Integration.

## Installation

Install development dependencies:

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

## Contributors

- Member A: Forward Kinematics and Pose Integration
- Member B: Inverse Kinematics
- Member C: Wheel Speed Saturation
