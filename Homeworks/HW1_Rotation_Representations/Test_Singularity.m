%Test case where singularity happens (angle near 180 degrees)
params_singular=[1,0,0,pi-eps]; %Near 180 degrees rotation about x-axis
R_singular=eulerRodriguesToRotation(params_singular);

%Test case where singularity does not happen
params_non_singular=[0.5,0.5,0.5,pi/4]; %45 degrees rotation about (1,1,1) axis
R_non_singular=eulerRodriguesToRotation(params_non_singular);

%Display the rotation matrices
disp('Rotation Matrix for Singular Case:');
disp(R_singular);
disp('Rotation Matrix for Non-Singular Case:');
disp(R_non_singular);
