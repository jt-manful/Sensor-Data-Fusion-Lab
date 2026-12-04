# Experiment 02 – Radar Sensor Simulation

## Overview

This experiment simulates noisy range and azimuth measurements from two stationary radar sensors observing a moving target. The measurements are transformed into the $x$-$y$ plane and compared with the target's ground-truth trajectory.

![Radar sensor simulation task](sensor-sim.png)

## Objectives

- Simulate two radars observing a moving target at regular intervals.
- Add normally distributed noise to range and azimuth measurements.
- Transform the measurements into $x$-$y$ Cartesian coordinates.
- Visualize the noisy measurements alongside the ground-truth trajectory.

## Initial Setup

The radar sampling interval is:

$$
\Delta T = 2\text{ s}
$$

The target state at sample $k$ is:

$$
\mathbf{x}_k =
\begin{pmatrix}
\mathbf{r}_k \\
\dot{\mathbf{r}}_k
\end{pmatrix}
$$

where $\mathbf{r}_k = (x_k,y_k,z_k)^\mathsf{T}$ is the target position and $\dot{\mathbf{r}}_k$ is its velocity.

The two radar positions are:

$$
\mathbf{r}_s^1 = (0,100,10)^\mathsf{T}\text{ km},
\qquad
\mathbf{r}_s^2 = (100,0,10)^\mathsf{T}\text{ km}
$$

The implementation uses the ground-truth trajectory from Experiment 01 with $v=20\text{ km/h}$, $a_x=10\text{ km}$, and $a_y=a_z=1\text{ km}$. It simulates radar samples from $t=0$ to $60\text{ s}$ at 2-second intervals. The radar times are specified in seconds and converted to hours to interpolate the ground-truth positions. Although the state notation includes velocity, the simulator uses the position samples only.

## Measurement Model

For a radar at $\mathbf{r}_s=(x_s,y_s,z_s)^\mathsf{T}$ and target position $\mathbf{r}_k=(x_k,y_k,z_k)^\mathsf{T}$, the simulator calculates the range and azimuth as:

$$
\begin{aligned}
r_k &=
\sqrt{(x_k-x_s)^2+(y_k-y_s)^2+(z_k-z_s)^2-z_s^2},\\
\varphi_k &=
\operatorname{atan2}(y_k-y_s,x_k-x_s).
\end{aligned}
$$

Independent, zero-mean Gaussian noise is added to each measurement:

$$
\begin{pmatrix}
\tilde{r}_k\\
\tilde{\varphi}_k
\end{pmatrix}
=
\begin{pmatrix}
r_k\\
\varphi_k
\end{pmatrix}
+
\begin{pmatrix}
\epsilon_r\\
\epsilon_\varphi
\end{pmatrix},
\qquad
\epsilon_r\sim\mathcal{N}(0,\sigma_r^2),
\quad
\epsilon_\varphi\sim\mathcal{N}(0,\sigma_\varphi^2).
$$

The standard deviations are:

| Measurement | Standard deviation |
|---|---|
| Range | $\sigma_r=10\text{ m}=0.01\text{ km}$ |
| Azimuth | $\sigma_\varphi=0.1^\circ$ |

The range noise is converted from metres to kilometres, and the azimuth noise from degrees to radians, before it is added. Azimuth measurements are wrapped to $[-\pi,\pi)$.

> **Model note:** The range expression above follows the supplied task and the implementation: it subtracts $z_s^2$ after summing the squared relative coordinates. It is not the conventional 3D Euclidean range formula.

## Cartesian Transformation

Because elevation is not measured, each noisy range-azimuth pair is mapped into the $x$-$y$ plane:

$$
\begin{aligned}
\tilde{x}_k &= x_s + \tilde{r}_k\cos(\tilde{\varphi}_k),\\
\tilde{y}_k &= y_s + \tilde{r}_k\sin(\tilde{\varphi}_k).
\end{aligned}
$$

These are 2D measurement locations; they do not estimate the target's height.

## Implementation and Visualization

The simulator interpolates the ground-truth positions at radar sampling times, then independently generates noisy range and azimuth measurements for each radar. A fixed random seed (`42`) makes the generated noise repeatable. Results include the sampled times, target positions, noisy and noise-free range/azimuth values, and Cartesian measurement coordinates.

The visualization contains:

- A full-scene view showing both radar locations and the target trajectory.
- A zoomed view comparing the noisy Cartesian measurements with the ground truth near the target.

Run the experiment from the repository root with:

```bash
uv run python -m sensor_data_fusion_lab.simulation.radar_sensor_sim
```

The plot is saved as `radar_sim.png` in the current working directory. The ground-truth generator also writes `trajectory.csv` there.

## Expected Results

The experiment should produce:

- Noisy range and azimuth measurements for both radars at 2-second intervals.
- Cartesian measurement points for both sensors.
- A visualization of the measurement points and ground-truth trajectory at full and zoomed scales.
- Repeatable results when run with the same input parameters.
