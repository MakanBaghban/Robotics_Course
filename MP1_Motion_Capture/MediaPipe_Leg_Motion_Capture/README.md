# Motion Capture with MediaPipe

The left knee and ankle are tracked in videos from two cameras to obtain 3D coordinates. From these, the rotation angles of the leg, rotation matrices and quaternions (q0–q3 = x, y, z, w) are computed and smoothed with a Savitzky–Golay filter.

`left_foot_workspace.py` extracts the coordinates from the videos, which are not included. To process the recorded data, run the second script from a dataset folder:

    cd Dataset_1
    python ../rotation_and_quaternion.py

| | Dataset 1 | Dataset 2 |
|---|---|---|
| Angles, raw | ![](Images/Dataset_1_Angles_Raw.png) | ![](Images/Dataset_2_Angles_Raw.png) |
| Angles, smoothed | ![](Images/Dataset_1_Angles.png) | ![](Images/Dataset_2_Angles.png) |
| Quaternion, raw | ![](Images/Dataset_1_Quaternion_Raw.png) | ![](Images/Dataset_2_Quaternion_Raw.png) |
| Quaternion, smoothed | ![](Images/Dataset_1_Quaternion.png) | ![](Images/Dataset_2_Quaternion.png) |

Requires `mediapipe`, `opencv-python`, `numpy`, `scipy` and `matplotlib`.
