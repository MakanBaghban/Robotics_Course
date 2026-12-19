clc;clear;
close all;

T = 8; % total sampling time
fs = 100; % sampling frequency
Ts = 1/fs; % sampling period
n = T * fs; % #samples

% connecting to Arduino
Serial_monitor = serialport('COM3',250000);
configureTerminator(Serial_monitor,'CR/LF');

w = zeros(n,1);
x = zeros(n,1);
y = zeros(n,1);
z = zeros(n,1);

% saving the data
for i = 1:n
 
 Quaternion = double(strsplit(readline(Serial_monitor)));
 
 w(i,:) = Quaternion(1);
 x(i,:) = Quaternion(2);
 y(i,:) = Quaternion(3);
 z(i,:) = Quaternion(4);   

end

%plotting Quaternion

time = (0: 1/fs : (n-1)/fs)';
figure

subplot(2,2,1)
plot(time , w ,DisplayName='w',LineWidth=1.5);
xlabel('t(s)')
ylabel('w')
legend
grid on

subplot(2,2,2)
plot(time , x ,DisplayName='x',LineWidth=1.5);
xlabel('t(s)')
ylabel('x')
legend
grid on

subplot(2,2,3)
plot(time , y ,DisplayName='y',LineWidth=1.5);
xlabel('t(s)')
ylabel('y')
legend
grid on

subplot(2,2,4)
plot(time , z ,DisplayName='z',LineWidth=1.5);
xlabel('t(s)')
ylabel('z')
legend
grid on

clear Serial_monitor