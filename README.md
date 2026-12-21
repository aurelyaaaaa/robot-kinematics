# Differential Drive Kinematics

Library Python sederhana untuk perhitungan kinematika robot differential drive.

## Features

- Forward kinematics
- Inverse kinematics
- Pose integration
- Wheel speed saturation

## Project Structure

- `diffdrive/`: Source code library
- `tests/`: Unit testing
- `.github/workflows/`: GitHub Actions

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
