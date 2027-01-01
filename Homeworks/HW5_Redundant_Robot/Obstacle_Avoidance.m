clc,clear,close all

theta = [pi/3; 0; 0; 0];
obstacle = [0.3; 0.45];
obstacle_radius = 0.1; % Radius of the obstacle

% Define the trajectory
t = linspace(0, 2*pi, 100);
x_traj = 0.4 * cos(5*t) + 0.1;
y_traj = 0.3 * sin(5*t) + sqrt(3)/2;
phi_traj = pi/3 * cos(5*t);

% Define function for Forward Kinematics
FK = @(theta) [0.4*cos(theta(1)) + 0.3*cos(sum(theta(1:2))) + 0.2*cos(sum(theta(1:3))) + 0.1*cos(sum(theta));
               0.4*sin(theta(1)) + 0.3*sin(sum(theta(1:2))) + 0.2*sin(sum(theta(1:3))) + 0.1*sin(sum(theta));
               sum(theta)];

% Define Jacobian
J = @(theta) [ -0.4*sin(theta(1)) - 0.3*sin(sum(theta(1:2))) - 0.2*sin(sum(theta(1:3))) - 0.1*sin(sum(theta)), -0.3*sin(sum(theta(1:2))) - 0.2*sin(sum(theta(1:3))) - 0.1*sin(sum(theta)), -0.2*sin(sum(theta(1:3))) - 0.1*sin(sum(theta)), -0.1*sin(sum(theta));
                0.4*cos(theta(1)) + 0.3*cos(sum(theta(1:2))) + 0.2*cos(sum(theta(1:3))) + 0.1*cos(sum(theta)),  0.3*cos(sum(theta(1:2))) + 0.2*cos(sum(theta(1:3))) + 0.1*cos(sum(theta)),  0.2*cos(sum(theta(1:3))) + 0.1*cos(sum(theta)),  0.1*cos(sum(theta));
                1, 1, 1, 1];

figure;
hold on;
grid on;
axis equal;
xlim([-0.5, 0.5]);
ylim([0, 1]);

% Plot
viscircles(obstacle', obstacle_radius, 'EdgeColor', 'k');

for i = 1:length(t)
    % Desired and Current end-effector position and orientation
    x_d = [x_traj(i); y_traj(i); phi_traj(i)];
    x_c = FK(theta);
    e = x_d - x_c;
    
    % Obstacle avoidance
    dist_to_obstacle = norm(x_c(1:2) - obstacle);
    if dist_to_obstacle < obstacle_radius
        repulsive_force = (obstacle_radius - dist_to_obstacle) * (x_c(1:2) - obstacle) / dist_to_obstacle^2;
        x_d(1:2) = x_d(1:2) + repulsive_force;
    end

    J_theta = J(theta);
    J_inv = pinv(J_theta);
    
    % Compute joint velocities
    theta_dot = J_inv * e;
    
    % Update joint angles
    theta = theta + 0.1 * theta_dot;

    clf;
    hold on;
    grid on;
    axis equal;
    xlim([-0.5, 0.5]);
    ylim([0, 1]);
    
    viscircles(obstacle', obstacle_radius, 'EdgeColor', 'k');
    plot(x_traj, y_traj, 'r--', 'LineWidth', 1);
    
    % Plot the robot
    % Link 1 to 4
    link1_x = [0, 0.4*cos(theta(1))];
    link1_y = [0, 0.4*sin(theta(1))];
    plot(link1_x, link1_y, 'b', 'LineWidth', 2);

    link2_x = [link1_x(2), link1_x(2) + 0.3*cos(sum(theta(1:2)))];
    link2_y = [link1_y(2), link1_y(2) + 0.3*sin(sum(theta(1:2)))];
    plot(link2_x, link2_y, 'g', 'LineWidth', 2);

    link3_x = [link2_x(2), link2_x(2) + 0.2*cos(sum(theta(1:3)))];
    link3_y = [link2_y(2), link2_y(2) + 0.2*sin(sum(theta(1:3)))];
    plot(link3_x, link3_y, 'r', 'LineWidth', 2);

    link4_x = [link3_x(2), link3_x(2) + 0.1*cos(sum(theta))];
    link4_y = [link3_y(2), link3_y(2) + 0.1*sin(sum(theta))];
    plot(link4_x, link4_y, 'c', 'LineWidth', 2);
    
    % The end-effector path
    plot(link4_x(2), link4_y(2), 'bo', 'MarkerSize', 5, 'MarkerFaceColor', 'b');

    pause(0.1);
end