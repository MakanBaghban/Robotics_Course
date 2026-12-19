import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial.transform import Rotation as R
from scipy.signal import savgol_filter


# Function to read coordinates from file
def read_coordinates(file_path):
    with open(file_path, "r") as file:
        lines = file.readlines()
    return np.array([float(coord) for coord in lines])


# File paths
ankle_x_file = "Ankle_X.txt"
ankle_y_file = "Ankle_Y.txt"
ankle_z_file = "Ankle_Z.txt"
knee_x_file = "Knee_X.txt"
knee_y_file = "Knee_Y.txt"
knee_z_file = "Knee_Z.txt"

# Read coordinates
ankle_x_coords = read_coordinates(ankle_x_file)
ankle_y_coords = read_coordinates(ankle_y_file)
ankle_z_coords = read_coordinates(ankle_z_file)
knee_x_coords = read_coordinates(knee_x_file)
knee_y_coords = read_coordinates(knee_y_file)
knee_z_coords = read_coordinates(knee_z_file)

# Combine coordinates
ankle_coords = np.column_stack((ankle_x_coords, ankle_y_coords, ankle_z_coords))
knee_coords = np.column_stack((knee_x_coords, knee_y_coords, knee_z_coords))


def compute_rotation_matrices(ankle_coords, knee_coords):
    rotation_matrices = []
    thetas = []

    for ankle_coord, knee_coord in zip(ankle_coords, knee_coords):
        # Calculate the vector between ankle and knee
        vector = knee_coord - ankle_coord

        # Normalize the vector
        direction = vector / np.linalg.norm(vector)

        # Calculate theta_x
        theta_x = np.arctan2(-direction[1], direction[2])

        # Calculate theta_y
        theta_y = np.arctan2(
            direction[0], np.sqrt(direction[1] ** 2 + direction[2] ** 2)
        )

        # Store theta values for this frame
        thetas.append((theta_x, theta_y))

        # Construct rotation matrix for this frame
        rotation_matrix = np.array(
            [
                [np.cos(theta_y), 0, np.sin(theta_y)],
                [
                    np.sin(theta_x) * np.sin(theta_y),
                    np.cos(theta_x),
                    -np.sin(theta_x) * np.cos(theta_y),
                ],
                [
                    -np.cos(theta_x) * np.sin(theta_y),
                    np.sin(theta_x),
                    np.cos(theta_x) * np.cos(theta_y),
                ],
            ]
        )

        rotation_matrices.append(rotation_matrix)

    return rotation_matrices, thetas


def compute_quaternion(rotation_matrix):
    # Convert rotation matrix to quaternion
    r = R.from_matrix(rotation_matrix)
    quat = r.as_quat()
    return quat


def compute_rotation_axis(rotation_matrix):
    # Compute rotation axis (e vector) from rotation matrix
    # The eigenvector corresponding to eigenvalue 1 of the rotation matrix is the rotation axis
    _, eigenvectors = np.linalg.eig(rotation_matrix)
    idx = np.argmax(np.isclose(np.abs(np.linalg.eigvals(rotation_matrix)), 1))
    rotation_axis = eigenvectors[:, idx].real
    return rotation_axis


# Compute rotation matrices and theta values for each frame
rotation_matrices, thetas = compute_rotation_matrices(ankle_coords, knee_coords)

# Compute quaternion and rotation axis for each frame
quaternions = [compute_quaternion(rot_matrix) for rot_matrix in rotation_matrices]
rotation_axes = [compute_rotation_axis(rot_matrix) for rot_matrix in rotation_matrices]


# Print results for each frame
for frame, (rotation_matrix, theta, quat, rotation_axis) in enumerate(
    zip(rotation_matrices, thetas, quaternions, rotation_axes), 1
):
    print("Frame", frame)
    print("Rotation Matrix:")
    print(rotation_matrix)
    print("Theta_x:", np.degrees(theta[0]), "degrees")
    print("Theta_y:", np.degrees(theta[1]), "degrees")
    print("Rotation Axis:", rotation_axis)
    print("Quaternion:", quat)
    print()

# Save theta_x, Theta_y, and rotation matrix for each frame to a text file
with open("rotation_data.txt", "w") as file:
    file.write("Frame\tTheta_x (degrees)\tTheta_y (degrees)\tRotation Matrix\n")
    for frame, (theta, rotation_matrix) in enumerate(zip(thetas, rotation_matrices), 1):
        file.write(
            f"{frame}\t{np.degrees(theta[0])}\t{np.degrees(theta[1])}\t{rotation_matrix}\n"
        )

# Save vector e and the value of quaternion at each frame to a text file
with open("quaternion_data.txt", "w") as file:
    file.write("Frame\tVector e\tQuaternion\n")
    for frame, (rotation_axis, quat) in enumerate(zip(rotation_axes, quaternions), 1):
        file.write(f"{frame}\t{rotation_axis}\t{quat}\n")


# Plotting
frames = np.arange(len(ankle_coords))
# Assuming frame rate of 30 frames per second
time = frames / 30.0

# Apply Savitzky-Golay filter for smoothing
window_size = 9  # Window size for smoothing
poly_order = 3  # Polynomial order
theta_x_smooth = savgol_filter([theta[0] for theta in thetas], window_size, poly_order)
theta_y_smooth = savgol_filter([theta[1] for theta in thetas], window_size, poly_order)


# Plot theta_x and theta_y
plt.figure(figsize=(8, 6))
plt.plot(time, np.degrees([theta[0] for theta in thetas]), label="Theta_x")
plt.plot(time, np.degrees([theta[1] for theta in thetas]), label="Theta_y")
plt.xlabel("Time (seconds)")
plt.ylabel("Angle (degrees)")
plt.title("Theta_x and Theta_y over Time")
plt.legend()
plt.grid(True)


# Plot quaternion components
plt.figure(figsize=(8, 6))
plt.plot(time, [quat[0] for quat in quaternions], label="q0")
plt.plot(time, [quat[1] for quat in quaternions], label="q1")
plt.plot(time, [quat[2] for quat in quaternions], label="q2")
plt.plot(time, [quat[3] for quat in quaternions], label="q3")
plt.xlabel("Time (seconds)")
plt.ylabel("Quaternion Component")
plt.title("Quaternion Components over Time")
plt.legend()
plt.grid(True)


# Plot smoothed theta_x and theta_y
plt.figure(figsize=(8, 6))
plt.plot(time, np.degrees(theta_x_smooth), label="Smoothed Theta_x")
plt.plot(time, np.degrees(theta_y_smooth), label="Smoothed Theta_y")
plt.xlabel("Time (seconds)")
plt.ylabel("Angle (degrees)")
plt.title("Smoothed Theta_x and Theta_y over Time")
plt.legend()
plt.grid(True)


# Plot quaternion components
quaternion_smooth = np.array(
    [savgol_filter(quat, window_size, poly_order) for quat in np.array(quaternions).T]
)


plt.figure(figsize=(8, 6))
plt.plot(time, quaternion_smooth[0], label="Smoothed q0")
plt.plot(time, quaternion_smooth[1], label="Smoothed q1")
plt.plot(time, quaternion_smooth[2], label="Smoothed q2")
plt.plot(time, quaternion_smooth[3], label="Smoothed q3")
plt.xlabel("Time (seconds)")
plt.ylabel("Quaternion Component")
plt.title("Smoothed Quaternion Components over Time")
plt.legend()
plt.grid(True)


# Show all plots
plt.show()
