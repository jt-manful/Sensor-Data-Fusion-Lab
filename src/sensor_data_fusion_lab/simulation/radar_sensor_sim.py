import numpy as np
from .ground_truth_generator import ground_truth
import matplotlib.pyplot as plt


def radar_sim(trajectory, t_start, t_end, radar_1, radar_2, sigma_r = 10, sigma_phi = 0.1,  dt=2,):

    # extract the grount truth
    time = trajectory['time']
    position = trajectory['position']


    # Generate measurement times
    radar_times = np.arange(
        t_start,
        t_end + dt,
        dt
    )

    # Convert radar sampling interval from seconds to hours (ground truth is in hours)
    radar_times_hours = radar_times / 3600

    # Interpolate target positions
    #This is an important step because the ground-truth generator might not 
    # produce positions at exactly the same times as the radar measurements.
    # so we interpolate target positions to correspond exactly to your radar sampling times
    target_positions = np.column_stack([
        np.interp(radar_times_hours, time, position[:, i])
        for i in range(3)
    ])

    # radar and azimuth measurements
    
    # Calculate relative target positions for each radar
    relative_radar1 = target_positions - radar_1
    relative_radar2 = target_positions - radar_2

    # Calculate true range
    range1 = np.sqrt(np.sum(relative_radar1**2, axis=1) - radar_1[2]**2)
    range2 = np.sqrt(np.sum(relative_radar2**2, axis=1) - radar_2[2]**2)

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

    # random number generator seed 42
    rng = np.random.default_rng(seed=42)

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
    # noise can take measurement out of the range, use modulus to bring it back in range
    noisy_azimuth1 = (noisy_azimuth1 + np.pi) % (2*np.pi) - np.pi #

    noisy_azimuth2 = azimuth2 + noise_phi2
    noisy_azimuth2 = (noisy_azimuth2 + np.pi) % (2*np.pi) - np.pi


    # convert to carts
    x1, y1 = convert_to_cartesian(
        radar_1, 
        noisy_range1,
        noisy_azimuth1
    )

    x2, y2 = convert_to_cartesian(
            radar_2, 
            noisy_range2,
            noisy_azimuth2
        )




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
        "radar1_x": x1,
        "radar1_y": y1,
        "radar2_x": x2,
        "radar2_y": y2,
    }




def convert_to_cartesian(radar_position, range, phi):
    x = radar_position[0] + range * np.cos(phi) 
    y = radar_position[1] + range * np.sin(phi)


    return x, y 



def plot_trajectory(results, radar_1, radar_2):
    true_x = results["target_positions"][:, 0]
    true_y = results["target_positions"][:, 1]

    fig, (ax_full, ax_zoom) = plt.subplots(1, 2, figsize=(14, 6))

    for ax in (ax_full, ax_zoom):
        ax.scatter(results["radar1_x"], results["radar1_y"],
                   color="red", s=15, label="Radar 1")
        ax.scatter(results["radar2_x"], results["radar2_y"],
                   color="green", s=15, label="Radar 2")
        ax.plot(true_x, true_y, "b-", linewidth=2, zorder=3, label="Ground Truth")
        ax.set_xlabel("X Position (km)")
        ax.set_ylabel("Y Position (km)")
        ax.grid(True)

    # Full view: include radar locations
    ax_full.scatter(*radar_1[:2], marker="^", color="red", s=100, label="Radar 1 Location")
    ax_full.scatter(*radar_2[:2], marker="^", color="green", s=100, label="Radar 2 Location")
    ax_full.set_title("Full Scene")
    ax_full.axis("equal")
    ax_full.legend()

    # Zoomed view: limits based on the data only
    all_x = np.concatenate([true_x, results["radar1_x"], results["radar2_x"]])
    all_y = np.concatenate([true_y, results["radar1_y"], results["radar2_y"]])
    pad = 0.2  # km
    ax_zoom.set_xlim(all_x.min() - pad, all_x.max() + pad)
    ax_zoom.set_ylim(all_y.min() - pad, all_y.max() + pad)
    ax_zoom.set_aspect("equal", adjustable="box")
    ax_zoom.set_title("Zoom on Target")
    ax_zoom.legend()

    fig.tight_layout()
    fig.savefig("radar_sim.png", dpi=300, bbox_inches="tight")
    plt.show()


if __name__ == "__main__":

    truth = ground_truth(20, 10, 1, 1)

    radar_1 = np.array([0, 100, 10])
    radar_2 = np.array([100, 0, 10])

    results = radar_sim(
    trajectory=truth,
    t_start=0,
    t_end=60,
    radar_1=radar_1,
    radar_2=radar_2,
)

    plot_trajectory(results, radar_1, radar_2)

    

    # print("Radar 1 ranges:", results["range1"])
    # print("Radar 1 azimuths:", results["azimuth1"])

    # print("Radar 2 ranges:", results["range2"])
    # print("Radar 2 azimuths:", results["azimuth2"])

    # print("Radar 1 x cor", results["radar1_x"])