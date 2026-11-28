# Experiment 02 – Radar Sensor Simulation

## Overview

The second experiment focuses on simulating normally distributed radar measurements.

**Objectives:**
- Build a radar sensor simulator that simulates how two radar sensors observe a moving target.
- Include measurement errors.
- Visualize the results.

![alt text](sensor-sim.png)

## Initial Setup

- **Time interval:**

$$
\Delta T = 2\text{ s}
$$

- **Target State:**

$$
\mathbf{x}_k =
\begin{pmatrix}
\mathbf{r}_k \\
\dot{\mathbf{r}}_k
\end{pmatrix}
$$

- **Radar Positions** ($$\mathbf{r}_s$$):

  - Radar 1 is located at:

$$
(x_s^1,y_s^1,z_s^1) = (0,100,10)\text{ km}
$$

  - Radar 2 is located at:

$$
(x_s^2,y_s^2,z_s^2) = (100,0,10)\text{ km}
$$

## Measurement Model

The radars measure the range ($$r$$) and azimuth angle ($$\varphi$$) of the target in the $$x-y$$ plane. The elevation angle is not measured.

For a radar at position:

$$
\mathbf{r}_s =
\begin{pmatrix}
x_s\\
y_s\\
z_s
\end{pmatrix}
$$

and a target at position:

$$
\mathbf{r}_k =
\begin{pmatrix}
x_k\\
y_k\\
z_k
\end{pmatrix}
$$

the true range and azimuth are:

$$
z_k^p =
\begin{pmatrix}
z_k^r\\
z_k^\varphi
\end{pmatrix}
=
\begin{pmatrix}
\sqrt{(x_k-x_s)^2+(y_k-y_s)^2+(z_k-z_s)^2}\\
\operatorname{atan2}(y_k-y_s,x_k-x_s)
\end{pmatrix}
+
\begin{pmatrix}
\sigma_r\,\operatorname{normrnd}(0,1)\\
\sigma_\varphi\,\operatorname{normrnd}(0,1)
\end{pmatrix}
$$

Normally distributed, zero-mean noise is added to simulate measurement errors:

- **Standard deviation in range:**

$$
\sigma_r = 10\text{ m} = 0.01\text{ km}
$$

- **Standard deviation in azimuth:**

$$
\sigma_\varphi = 0.1^\circ
$$