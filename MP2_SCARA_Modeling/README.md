# Mini Project 2: Kinematics and Dynamics of a SCARA Robot

Modeling of a 4-DOF SCARA manipulator (prismatic, revolute, revolute, prismatic) in MATLAB, compared with a Simscape simulation.

<p align="center">
  <img src="Images/Simscape_Model.jpg" width="450" alt="Simscape model">
  <img src="Images/Simscape_Side_View.jpg" width="400" alt="Side view of the model">
</p>

## DH Parameters

<p align="center">
  <img src="Images/DH_Frames.png" width="450" alt="DH frames on the model">
  <img src="Images/DH_Frames_Dimensions.png" width="450" alt="DH frames and robot dimensions">
  <br>
  <em>Frames on the Simscape model and on the ABB IRB 910SC dimension drawing</em>
</p>

| i | a (m) | b (m) | α | θ |
|---|-------|-------|---|---|
| 1 | 0 | b1 | π/2 | 0 |
| 2 | 0.4 | 0.2511 | 0 | θ2 |
| 3 | 0.25 | 0 | 0 | θ3 |
| 4 | 0 | b4 | 0 | 0 |

## Contents
- **Kinematics:** forward kinematics (`Forward_Kinematics.mlx`) and Jacobian (`Jacobian_Matrix.mlx`)
- **Dynamics:** Euler-Lagrange model (`Derive_Dynamic_Model.m`, `Dynamic_Model_Trajectory.m`), exported as `OpenMan_torquesandforce.m`
- **Trajectory:** 4-5-6-7 polynomial motion over 1 s (`Generate_Trajectory.m`)

<p align="center">
  <img src="Images/Trajectory.jpg" width="450" alt="Normalized position, velocity and acceleration">
</p>

## Results

| Joint | Dynamic model | Simscape |
|-------|---------------|----------|
| F1 | ![](Images/Model_F1.jpg) | ![](Images/Simscape_F1.jpg) |
| τ2 | ![](Images/Model_Tau2.jpg) | ![](Images/Simscape_Tau2.jpg) |
| τ3 | ![](Images/Model_Tau3.jpg) | ![](Images/Simscape_Tau3.jpg) |
| F4 | ![](Images/Model_F4.jpg) | ![](Images/Simscape_F4.jpg) |

F4 agrees closely and F1 approximately. For τ2 and τ3 the curves have similar shapes, but the model predicts peaks about 2 and 8 times larger than Simscape.

## Running the Simulation
Run `Generate_Trajectory.m`, `Simulink/SCARA_Model.slx`, `Compute_Joint_Torques.m` and then `Plot_Results.m`, with the `MATLAB` folder on the path. The STL files are in `Simulink/STL_Files`, and their paths must be set in the model blocks.
