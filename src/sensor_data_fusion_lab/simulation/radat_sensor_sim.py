import numpy as np
from .ground_truth_generator import ground_truth


def radar_sim(trajectory, t_start, t_end, radar_1, radar_2, sigma_r = 10, sigma_phi = 0.1,  dt=2, steps=1000):

    # extract the grount truth
    time = trajectory['time']
    position = trajectory['position']

    # Convert radar sampling interval from seconds to hours
    dt_hours = dt / 3600

    # Generate measurement times
    radar_times = np.arange(
        t_start,
        t_end + dt,
        dt
    )

    radar_times_hours = radar_times / 3600

    # Interpolate target positions
    target_positions = np.column_stack([
        np.interp(radar_times_hours, time, position[:, i])
        for i in range(3)
    ])

    # radar and azimuth measurements
    
    # Calculate relative target positions for each radar
    relative_radar1 = target_positions - radar_1
    relative_radar2 = target_positions - radar_2

    # Calculate true range
    range1 = np.linalg.norm(relative_radar1, axis=1)
    range2 = np.linalg.norm(relative_radar2, axis=1)

    # Calculate true azimuth
    azimuth1 = np.arctan2(
        relative_radar1[:, 1],
        relative_radar1[:, 0]
    )

    azimuth2 = np.arctan2(
        relative_radar2[:, 1],
        relative_radar2[:, 0]
    )

    # adding noise
    sigma_r = sigma_r / 1000
    sigma_phi = np.deg2rad(sigma_phi)

    # random number generator
    rng = np.random.default_rng()

    # Generate range noise
    noise_r1 = rng.normal(0, sigma_r, len(range1))
    noise_r2 = rng.normal(0, sigma_r, len(range2))

    # Generate azimuth noise
    noise_phi1 = rng.normal(0, sigma_phi, len(azimuth1))
    noise_phi2 = rng.normal(0, sigma_phi, len(azimuth2))

    # Noisy range measurements
    noisy_range1 = range1 + noise_r1
    noisy_range2 = range2 + noise_r2

    # Noisy azimuth measurements
    noisy_azimuth1 = azimuth1 + noise_phi1
    noisy_azimuth2 = azimuth2 + noise_phi2

    # Store measurements
    measurements = {
        "range1": noisy_range1,
        "azimuth1": noisy_azimuth1,
        "range2": noisy_range2,
        "azimuth2": noisy_azimuth2,
    }

    return {
        "time": radar_times,
        "target_positions": target_positions,   # true positions (for reference)
        # Noisy measurements
        "range1": measurements["range1"],
        "azimuth1": measurements["azimuth1"],
        "range2": measurements["range2"],
        "azimuth2": measurements["azimuth2"],
        # True (noise-free) values for evaluation
        "range1_true": range1,
        "azimuth1_true": azimuth1,
        "range2_true": range2,
        "azimuth2_true": azimuth2,
    }







if __name__ == "__main__":

    truth = ground_truth(20, 10, 1, 1)

    radar_1 = np.array([0, 100, 10])
    radar_2 = np.array([100, 0, 10])
    # def radar_sim(trajectory, t_start, t_end, r1_pos, r2_pos, dt=2, steps=1000):

    results = radar_sim(
    trajectory=truth,
    t_start=0,
    t_end=60,
    radar_1=radar_1,
    radar_2=radar_2,
)

    print("Radar 1 ranges:", results["range1"])
    print("Radar 1 azimuths:", results["azimuth1"])

    print("Radar 2 ranges:", results["range2"])
    print("Radar 2 azimuths:", results["azimuth2"])