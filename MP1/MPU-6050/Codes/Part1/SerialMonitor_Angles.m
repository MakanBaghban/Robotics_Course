clc;clear;
close all;

T = 10; % total sampling time
fs = 100; % sampling frequency
Ts = 1/fs; % sampling period
n = T * fs; % #samples

% connecting to Arduino
Serial_monitor = serialport('COM3',250000);
configureTerminator(Serial_monitor,'CR/LF');

Roll  = zeros(n,1);
Pitch = zeros(n,1);
Yaw   = zeros(n,1);

% saving the data
for i = 1:n
 
 Angles= double(strsplit(readline(Serial_monitor)));
 
 Roll(i,:)  = Angles(1);
 Pitch(i,:) = Angles(2);
 Yaw(i,:)   = Angles(3);
    
end

%plotting step response
time = (0: 1/fs : (n-1)/fs)';
figure
title('Angles (degree)');

subplot(3,1,1)
plot(time , Roll,DisplayName='Roll',LineWidth=1.5);
xlabel('t(s)')
ylabel('Roll')
legend
grid on

subplot(3,1,2)
plot(time , Pitch,DisplayName='Pitch',LineWidth=1.5);
xlabel('t(s)')
ylabel('Pitch')
legend
grid on

subplot(3,1,3)
plot(time , Yaw,DisplayName='Yaw',LineWidth=1.5);
xlabel('t(s)')
ylabel('Yaw')
legend
grid on

clear Serial_monitor