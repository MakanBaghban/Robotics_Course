clc,clear,close all

l1 = 0.4;
l2 = 0.3;
l3 = 0.2;
l4 = 0.1;
theta1_init = pi / 3;
theta2_init = 0;
theta3_init = 0;
theta4_init = 0;
x_obs = 0.2;
y_obs = 0.5;
obs_radius = 0.05;

t = linspace(0, 2 * pi, 100);
x_traj = 0.4 * cos(5 * t) + 0.1;
y_traj = 0.3 * sin(5 * t) + sqrt(3) / 2;
phi_traj = pi / 3 * cos(5 * t);

figure;
hold on;
axis equal;
grid on;
xlabel('X [m]');
ylabel('Y [m]');
title('Manipulator Motion with Collision Avoidance');
xlim([-0.5 1]);
ylim([-0.5 1]);

% Plot
viscircles([x_obs, y_obs], obs_radius, 'Color', 'r');


for i = 1:length(t)
    xd = x_traj(i);
    yd = y_traj(i);
    phid = phi_traj(i);

    [theta1, theta2, theta3, theta4] = inverseKinematics(xd, yd, phid, l1, l2, l3, l4, theta1_init, theta2_init, theta3_init, theta4_init);
    [theta1, theta2, theta3, theta4] = avoidCollision(theta1, theta2, theta3, theta4, l1, l2, l3, l4, x_obs, y_obs, obs_radius);

    plotManipulator(theta1, theta2, theta3, theta4, l1, l2, l3, l4);

    pause(0.1);

    theta1_init = theta1;
    theta2_init = theta2;
    theta3_init = theta3;
    theta4_init = theta4;
end

% Functions for inverse kinematics, collision avoidance, and plotting
function [theta1, theta2, theta3, theta4] = inverseKinematics(xd, yd, phid, l1, l2, l3, l4, theta1_init, theta2_init, theta3_init, theta4_init)
    theta1 = atan2(yd, xd) - phid;
    theta2 = acos((xd^2 + yd^2 - l1^2 - l2^2) / (2 * l1 * l2));
    theta3 = acos(((xd - l1 * cos(theta1))^2 + (yd - l1 * sin(theta1))^2 - l2^2 - l3^2) / (2 * l2 * l3));
    theta4 = phid - (theta1 + theta2 + theta3);
end

function [theta1, theta2, theta3, theta4] = avoidCollision(theta1, theta2, theta3, theta4, l1, l2, l3, l4, x_obs, y_obs, obs_radius)
    [x1, y1] = forwardKinematics(theta1, theta2, theta3, theta4, l1, l2, l3, l4);
    if norm([x1 - x_obs, y1 - y_obs]) < obs_radius
        theta1 = theta1 + 0.1;
        theta2 = theta2 + 0.1;
        theta3 = theta3 + 0.1;
        theta4 = theta4 + 0.1;
    end
end

function [x1, y1] = forwardKinematics(theta1, theta2, theta3, theta4, l1, l2, l3, l4)
    x1 = l1 * cos(theta1);
    y1 = l1 * sin(theta1);
end

function plotManipulator(theta1, theta2, theta3, theta4, l1, l2, l3, l4)
    % Calculate link positions
    x0 = 0;
    y0 = 0;
    x1 = l1 * cos(theta1);
    y1 = l1 * sin(theta1);
    x2 = x1 + l2 * cos(theta1 + theta2);
    y2 = y1 + l2 * sin(theta1 + theta2);
    x3 = x2 + l3 * cos(theta1 + theta2 + theta3);
    y3 = y2 + l3 * sin(theta1 + theta2 + theta3);
    x4 = x3 + l4 * cos(theta1 + theta2 + theta3 + theta4);
    y4 = y3 + l4 * sin(theta1 + theta2 + theta3 + theta4);

    % Plot the links
    plot([x0, x1], [y0, y1], 'b', 'LineWidth', 2);
    plot([x1, x2], [y1, y2], 'g', 'LineWidth', 2);
    plot([x2, x3], [y2, y3], 'm', 'LineWidth', 2);
    plot([x3, x4], [y3, y4], 'k', 'LineWidth', 2);
    
    % Plot the joints
    plot(x1, y1, 'ko', 'MarkerFaceColor', 'r');
    plot(x2, y2, 'ko', 'MarkerFaceColor', 'r');
    plot(x3, y3, 'ko', 'MarkerFaceColor', 'r');
    plot(x4, y4, 'ko', 'MarkerFaceColor', 'r');

    % Plot the end effector
    plot(x4, y4, 'bo', 'MarkerFaceColor', 'b');

    drawnow;
end
