# import libraries
import numpy as np
import matplotlib.pylab as plt


def ground_truth(v, a_x, a_y, a_z, steps=1000):

    max_time = a_x/v


    # store trajectory 
    trajectory =  np.zeros((steps,3))

    # define time range
    time = np.linspace(0, max_time, steps)
       
    # modelling the motion through time
    omega_y = (4 * np.pi * v) / a_x
    omega_z = (np.pi * v) / a_x


    #postion 
    x = v * time
    y = a_y * np.sin(omega_y*time)
    z= a_z * np.sin(omega_z*time)
    position = np.column_stack((x,y,z))

    # velocity
    vx = np.full_like(time, v)  
    vy = a_y * omega_y * np.cos(omega_y * time)
    vz = a_z * omega_z * np.cos(omega_z * time)
    velocity = np.column_stack((vx, vy, vz))

    # acceleation
    ax = np.zeros_like(time)    # no acceleration along X
    ay = -a_y * (omega_y ** 2) * np.sin(omega_y * time)
    az = -a_z * (omega_z ** 2) * np.sin(omega_z * time)
    acceleration = np.column_stack((ax, ay, az))


    # Unit tangent vectors
    speed = np.linalg.norm(velocity, axis=1)
    tangent = velocity / speed[:, np.newaxis]

    # Save results
    save_trajectory(time, position, velocity, acceleration)

    # Visualize results
    # plot_trajectory(time, position, velocity, acceleration)

    return {
        "time": time,
        "position": position,
        "velocity": velocity,
        "acceleration": acceleration,
        "tangent": tangent
    }


def save_trajectory(time, position, velocity, acceleration):

    data = np.column_stack((
        time,
        position,
        velocity,
        acceleration
    ))

    header = "time,x,y,z,vx,vy,vz,ax,ay,az"

    np.savetxt(
        "trajectory.csv",
        data,
        delimiter=",",
        header=header,
        comments=""
    )


def plot_trajectory(results):

    fig = plt.figure(figsize=(15, 10))

    # plot trajectory
    ax1 = fig.add_subplot(2, 2, 1, projection="3d")

    ax1.plot(
        results["position"][:, 0],
        results["position"][:, 1],
        results["position"][:, 2],
        color="royalblue",
        linewidth=2,
        label="Ground Truth"
    )

    ax1.scatter(*results["position"][0], color="green", s=50, label="Start")
    ax1.scatter(*results["position"][-1], color="red", s=50, label="End")

    ax1.set_xlabel("X (km)")
    ax1.set_ylabel("Y (km)")
    ax1.set_zlabel("Z (km)")
    ax1.set_title("3D Ground Truth Trajectory")
    ax1.legend()

  # posiiton vs time
    ax2 = fig.add_subplot(2, 2, 2)

    labels = ["X", "Y", "Z"]
    colors = ["royalblue", "green", "red"]

    for i in range(3):
        ax2.plot(
            results["time"],
            results["position"][:, i],
            label=labels[i],
            color=colors[i]
        )

    ax2.set_title("Position vs Time")
    ax2.set_xlabel("Time (hours)")
    ax2.set_ylabel("Position (km)")
    ax2.grid(True)
    ax2.legend()

   
    # velocity vs time
    ax3 = fig.add_subplot(2, 2, 3)

    for i in range(3):
        ax3.plot(
            results["time"],
            results["velocity"][:, i],
            label=labels[i],
            color=colors[i]
        )

    ax3.set_title("Velocity vs Time")
    ax3.set_xlabel("Time (hours)")
    ax3.set_ylabel("Velocity (km/h)")
    ax3.grid(True)
    ax3.legend()

    # acceleration vs Time
    ax4 = fig.add_subplot(2, 2, 4)

    for i in range(3):
        ax4.plot(
            results["time"],
            results["acceleration"][:, i],
            label=labels[i],
            color=colors[i]
        )

    ax4.set_title("Acceleration vs Time")
    ax4.set_xlabel("Time (hours)")
    ax4.set_ylabel("Acceleration (km/h²)")
    ax4.grid(True)
    ax4.legend()

    plt.tight_layout()

    plt.savefig("ground_truth.png", dpi=300, bbox_inches="tight")
    plt.show()


if __name__ == "__main__":
    results = ground_truth(20, 10, 1, 1)
    plot_trajectory(results)