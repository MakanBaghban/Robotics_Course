clc,clear

t=0:0.1:10;
L1=17;
L2=19;
L3=23;

x=L1*cos((pi/4)+(pi*sin(pi.*t/5)/9))+L2*cos((5*pi/12)+(pi*sin(pi.*t/5)/9)+(pi*cos(pi.*t/10)/18))+L3*cos((11*pi/36)+(pi*sin(pi.*t/5)/9)+(pi*cos(pi.*t/10)/18)-(pi*sin(pi.*t/15)/36));
y=L1*sin((pi/4)+(pi*sin(pi.*t/5)/9))+L2*sin((5*pi/12)+(pi*sin(pi.*t/5)/9)+(pi*cos(pi.*t/10)/18))+L3*sin((11*pi/36)+(pi*sin(pi.*t/5)/9)+(pi*cos(pi.*t/10)/18)-(pi*sin(pi.*t/15)/36));
phi=(11*pi/36)+(pi*sin(pi.*t/5)/9)+(pi*cos(pi.*t/10)/18)-(pi*sin(pi.*t/15)/36);
theta_1=(pi/4)+(pi*sin(pi.*t/5)/9);
theta_2=(pi*cos(pi.*t/10)/18)+pi/6;
theta_3=-(pi*sin(pi.*t/15)/36)-pi/9;

THETA1=[];
THETA2=[];
THETA3=[];
syms theta1 theta2 theta3

for i=1:101
eq1= L1*cos(theta1)+L2*cos(theta1+theta2)+L3*cos(theta1+theta2+theta3)==x(i);
eq2= L1*sin(theta1)+L2*sin(theta1+theta2)+L3*sin(theta1+theta2+theta3)==y(i);
eq3= theta1+theta2+theta3==phi(i);
s= vpasolve([eq1,eq2,eq3],[theta1,theta2,theta3]);
THETA1 = [THETA1;double(vpa(s.theta1))]; 
THETA2 = [THETA2;double(vpa(s.theta2))]; 
THETA3 = [THETA3;double(vpa(s.theta3))]; 
end

figure
plot(theta_1)
grid on
hold on
plot(THETA1)
xlabel('time (s)')
ylabel('theta1 (rad)')
title('theta 1 check')
legend('Part b','Part a')

figure
plot(theta_2)
grid on
hold on
plot(THETA2)
xlabel('time (s)')
ylabel('theta2 (rad)')
title('theta 2 check')
legend('Part b','Part a')

figure
plot(theta_3)
grid on
hold on
plot(THETA3)
xlabel('time (s)')
ylabel('theta3 (rad)')
title('theta 3 check')
legend('Part b','Part a')
