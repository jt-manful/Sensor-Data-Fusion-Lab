
# Sensor Data Fusion Lab

A collection of practical experiments and reusable tools exploring **sensor simulation, state estimation, and multi-sensor data fusion** using Python.

The goal of this repository is to understand how information from different sensors can be processed and combined to estimate the position and motion of objects in dynamic environments.

## Project Overview

This project explores fundamental concepts in sensor data processing, robotics, autonomous systems, and object tracking.

It combines theoretical concepts with practical Python implementations, simulations, and visualizations.

## Core Topics

- **Ground Truth Modeling:** Generate reference trajectories and calculate position, velocity, and acceleration.
- **Sensor Simulation:** Model sensor characteristics and generate synthetic measurements.
- **Measurement Processing:** Handle noisy measurements, coordinate transformations, and uncertainty.
- **State Estimation:** Estimate object states from incomplete and noisy observations.
- **Sensor Fusion:** Combine information from multiple sensors to improve estimation.
- **Visualization:** Analyze trajectories, measurements, estimation errors, and uncertainty.

## Repository Structure

```text
sensor-data-fusion-lab/
│
├── src/sensor_fusion/
│   ├── simulation/
│   ├── sensors/
│   ├── estimation/
│   ├── fusion/
│   ├── visualization/
│   └── utils/
│
├── examples/
├── tests/
├── docs/
├── results/
│
├── README.md
├── requirements.txt
├── pyproject.toml
├── .gitignore
└── LICENSE
```


## Getting Started

### Requirements

- Python 3.10+
- Git
- [uv](https://docs.astral.sh/uv/) - Python package and project manager

### Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/sensor-data-fusion-lab.git
cd sensor-data-fusion-lab
```

Create and activate a virtual environment:

```bash
uv venv
```

**Windows (PowerShell)**
```powershell
.venv\Scripts\activate
```

**Linux/macOS**
```bash
source .venv/bin/activate
```

Install project dependencies:

```bash
uv sync
```

This creates the virtual environment (if needed) and installs the project along with its dependencies as defined in `pyproject.toml` and `uv.lock`.

### Running Experiments

Run Python scripts using uv:

```bash
uv run python examples/radar_ground_truth/main.py
```

### Running Tests

Run the test suite with:

```bash
uv run pytest
```
## Technologies

| Technology | Application |
|---|---|
| Python | Main programming language |
| NumPy | Numerical computations |
| SciPy | Scientific computing |
| Matplotlib | Data visualization |
| Pandas | Data processing |
| Pytest | Automated testing |




## Experiments

The repository is organized into practical experiments, each focusing on a specific aspect of sensor data fusion.

| Experiment | Description | Documentation |
|---|---|---|
| 01 – Ground Truth Generation | Generate and analyze a 3D reference trajectory, including velocity and acceleration. | [Experiment 01](docs/experiment-01-ground-truth.md) |
| 02 – Radar Sensor Simulation | Simulate noisy radar measurements and transform them into Cartesian coordinates. |  [Experiment 02](docs/experiment-02-radar-sensor-sim.md) |

## Project Goals

Build a structured collection of reusable implementations and practical experiments connecting theoretical sensor fusion concepts with applications in robotics, autonomous systems, and object tracking.
