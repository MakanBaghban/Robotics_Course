clc,clear,close all

theta = [pi/3; 0; 0; 0];
obstacle = [0.3; 0.45];

% Define the trajectory
t = linspace(0, 2*pi, 100);
x_traj = 0.4 * cos(5*t) + 0.1;
y_traj = 0.3 * sin(5*t) + sqrt(3)/2;
phi_traj = pi/3 * cos(5*t);

FK = @(theta) [0.4*cos(theta(1)) + 0.3*cos(sum(theta(1:2))) + 0.2*cos(sum(theta(1:3))) + 0.1*cos(sum(theta));
               0.4*sin(theta(1)) + 0.3*sin(sum(theta(1:2))) + 0.2*sin(sum(theta(1:3))) + 0.1*sin(sum(theta));
               sum(theta)];

J = @(theta) [ -0.4*sin(theta(1)) - 0.3*sin(sum(theta(1:2))) - 0.2*sin(sum(theta(1:3))) - 0.1*sin(sum(theta)), -0.3*sin(sum(theta(1:2))) - 0.2*sin(sum(theta(1:3))) - 0.1*sin(sum(theta)), -0.2*sin(sum(theta(1:3))) - 0.1*sin(sum(theta)), -0.1*sin(sum(theta));
                0.4*cos(theta(1)) + 0.3*cos(sum(theta(1:2))) + 0.2*cos(sum(theta(1:3))) + 0.1*cos(sum(theta)),  0.3*cos(sum(theta(1:2))) + 0.2*cos(sum(theta(1:3))) + 0.1*cos(sum(theta)),  0.2*cos(sum(theta(1:3))) + 0.1*cos(sum(theta)),  0.1*cos(sum(theta));
                1, 1, 1, 1];

for i = 1:length(t)
    % Desired and Current end-effector position and orientation
    x_d = [x_traj(i); y_traj(i); phi_traj(i)];
    x_c = FK(theta);
    e = x_d - x_c;

    J_theta = J(theta);
    J_inv = pinv(J_theta);
    
    % Compute joint velocities
    theta_dot = J_inv * e;
    
    % Update joint angles
    theta = theta + 0.1 * theta_dot;
    
    % Plot
    clf;
    hold on;
    % Link 1 to 4
    plot([0, 0.4*cos(theta(1))], [0, 0.4*sin(theta(1))], 'b', 'LineWidth', 2);
    plot([0.4*cos(theta(1)), 0.4*cos(theta(1)) + 0.3*cos(sum(theta(1:2)))], [0.4*sin(theta(1)), 0.4*sin(theta(1)) + 0.3*sin(sum(theta(1:2)))], 'g', 'LineWidth', 2);
    plot([0.4*cos(theta(1)) + 0.3*cos(sum(theta(1:2))), 0.4*cos(theta(1)) + 0.3*cos(sum(theta(1:2))) + 0.2*cos(sum(theta(1:3)))], [0.4*sin(theta(1)) + 0.3*sin(sum(theta(1:2))), 0.4*sin(theta(1)) + 0.3*sin(sum(theta(1:2))) + 0.2*sin(sum(theta(1:3)))], 'r', 'LineWidth', 2);
    plot([0.4*cos(theta(1)) + 0.3*cos(sum(theta(1:2))) + 0.2*cos(sum(theta(1:3))), 0.4*cos(theta(1)) + 0.3*cos(sum(theta(1:2))) + 0.2*cos(sum(theta(1:3))) + 0.1*cos(sum(theta))], [0.4*sin(theta(1)) + 0.3*sin(sum(theta(1:2))) + 0.2*sin(sum(theta(1:3))), 0.4*sin(theta(1)) + 0.3*sin(sum(theta(1:2))) + 0.2*sin(sum(theta(1:3))) + 0.1*sin(sum(theta))], 'c', 'LineWidth', 2);
    
    % obstacle
    plot(obstacle(1), obstacle(2), 'ko', 'MarkerSize', 10, 'MarkerFaceColor', 'k');
    
    % axis limits
    axis equal;
    xlim([-0.5, 0.5]);
    ylim([0, 1]);
    
    pause(0.1);
end