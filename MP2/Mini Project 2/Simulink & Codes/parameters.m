clc
clear all
close all
syms b1 theta2 theta3 b4
syms b1_dot theta2_dot theta3_dot b4_dot b1_ddot theta2_ddot theta3_ddot b4_ddot

%% Physical Data
% Link0
mass_link0 = 0.8;
com_link0_ros = [0.0000000e+00 0.0000000e+00 0.0000000e+00]';
I0_ros = [0.44 , 0.0           , 0.0
            0.0         ,  0.003, 0.0
         0.0 ,  0.0          , 0.44];
% Link1
mass_link1 = 0.8;
com_link1_ros = [0.15 0.08 0.1]';
I1_ros = [2000 , 2.0           , 160
            2.0         ,  3000, 1.0
         160 ,  1.0          , 2000].*(10^(-6));
% Link2
mass_link2 = 1.2;
com_link2_ros = [0.35 0.1 0.25]';
I2_ros = [1600 , -0.25, -1200
     -0.25,  30000, 0.05
     -1200,  0.05, 30000].*(10^(-6));
% Link3
mass_link3 = 0.85;
com_link3_ros = [0.45 0.1 0.3]';
I3_ros = [6000, -0.3, 1300
      -0.3, 15000, -0.3
     1300, -0.3, 12000].*(10^(-6));
% Link4
mass_link4 = 0.15;
com_link4_ros = [0.65 0.02 0.4]';
I4_ros = [3000, 0.07, 0.04
         0.07,  3000,  0.1
         0.04,  0.1,  20].*(10^(-6));

%% D-H Form
% T = [Q,P;0,1];
% Com_dh = T*Com_link
% I_dh = Q*I*Q'

% Write your code here

%% First dot ( Write W and N vectors)

% Write your code here

%% Final calculation ( Energy eq. - Use the paper )

% Write your code here

%% Euler-Lagrange equations (jacobian etc. )

% Write your code here

%% Matlab Function

% For example, this code, convert your ForceandTorques Matrix equations to "OpenMan_torquesandforce" function to use later
% This will generate a function that output your calculations based on yuour symbolic inputs
ForceandTorques = [Fb1;Tt2;Tt3;Fb4];
ForceandTorques = simplify(ForceandTorques);
matlabFunction(ForceandTorques,'File','OpenMan_torquesandforce');