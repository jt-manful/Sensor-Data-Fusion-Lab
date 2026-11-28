
# Experiment 01 – Ground Truth Generation

## Overview

The first experiment focuses on generating a ground truth trajectory for a vehicle moving along a 3D mountain-pass road.

The objective is to develop a reference model of an object's motion and understand how its position, velocity, and acceleration evolve over time.

This ground truth model will serve as a reference for future experiments involving sensor simulation, measurement processing, and state estimation.

![task from slides](ground-truth.png)

## Objectives

- Generate a 3D trajectory using a mathematical motion model.
- Calculate position, velocity, and acceleration over time.
- Compute unit tangent vectors along the trajectory.
- Visualize the trajectory and its motion characteristics.
- Analyze the temporal behaviour of the simulated vehicle.

## Motion Model

Consider a vehicle moving along a 3D mountain-pass trajectory described by:

$$
\mathbf{r}(t) =
\begin{pmatrix}
x(t) \\
y(t) \\
z(t)
\end{pmatrix}
=
\begin{pmatrix}
vt \\
a_y \sin\left(\frac{4\pi vt}{a_x}\right) \\
a_z \sin\left(\frac{2\pi vt}{a_x}\right)
\end{pmatrix}
$$

The simulation parameters are:

| Parameter | Value |
|---|---|
| Forward velocity ($v$) | 20 km/h |
| Forward distance ($a_x$) | 10 km |
| Lateral amplitude ($a_y$) | 1 km |
| Vertical amplitude ($a_z$) | 1 km |
| Time interval | $t \in [0, a_x/v]$ |

## Tasks

### 1. Trajectory Generation

- Implement the mathematical trajectory model.
- Generate position samples over the specified time interval.
- Plot the resulting 3D trajectory.
- Experiment with alternative parameter values.

### 2. Velocity and Acceleration

Calculate the velocity and acceleration vectors:

$$
\dot{\mathbf{r}}(t) =
\begin{pmatrix}
\dot{x}(t) \\
\dot{y}(t) \\
\dot{z}(t)
\end{pmatrix}
$$

$$
\ddot{\mathbf{r}}(t) =
\begin{pmatrix}
\ddot{x}(t) \\
\ddot{y}(t) \\
\ddot{z}(t)
\end{pmatrix}
$$

Visualize both vectors and analyze how they change throughout the trajectory.

### 3. Unit Tangent Vectors

Calculate the unit tangent vector at each point along the trajectory:

$$
\mathbf{t}(t) =
\frac{\dot{\mathbf{r}}(t)}
{\|\dot{\mathbf{r}}(t)\|}
$$

This vector describes the instantaneous direction of motion.

### 4. Motion Analysis

Plot the following quantities over the simulation time:

- Position magnitude: $\|\mathbf{r}(t)\|$
- Velocity magnitude: $\|\dot{\mathbf{r}}(t)\|$
- Acceleration magnitude: $\|\ddot{\mathbf{r}}(t)\|$

### 5. Discussion

Analyze the temporal behaviour of the trajectory.

Consider:

- How does the vehicle move through 3D space?
- How do velocity and acceleration change?
- How does the trajectory geometry influence the direction of motion?
- How do different parameter values affect the resulting trajectory?

## Expected Results

The experiment should produce:

- A 3D visualization of the ground truth trajectory.
- Position, velocity, and acceleration data.
- Unit tangent vectors along the trajectory.
- Plots showing the temporal evolution of motion characteristics.

