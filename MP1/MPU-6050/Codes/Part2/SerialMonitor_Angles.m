clc;clear;
close all;

T = 10; % total sampling time
fs = 100; % sampling frequency
Ts = 1/fs; % sampling period
n = T * fs; % #samples

% connecting to Arduino
Serial_monitor = serialport('COM3',250000);
configureTerminator(Serial_monitor,'CR/LF');

    % No filter
    Roll  = zeros(n,1);
    CompRoll  = zeros(n,1);
    KalmanRoll  = zeros(n,1);
    
    %Complementary
    Pitch = zeros(n,1);
    CompPitch = zeros(n,1);
    KalmanPitch = zeros(n,1);
    
    %Kalman
    Yaw   = zeros(n,1);
    CompYaw   = zeros(n,1);
    KalmanYaw   = zeros(n,1);


% saving the data
for i = 1:n
 
 Angles= double(strsplit(readline(Serial_monitor)));
 
 % No filter
 Roll(i,:)  = Angles(1);
 Pitch(i,:) = Angles(2);
 Yaw(i,:)   = Angles(3);
 
 %Complementary
 CompRoll(i,:)  = Angles(4);
 CompPitch(i,:) = Angles(5);
 CompYaw(i,:)   = Angles(6);
 
 %Kalman
 KalmanRoll(i,:)  = Angles(7);
 KalmanPitch(i,:) = Angles(8);
 KalmanYaw(i,:)   = Angles(9);

end

%plotting Angles
time = (0: 1/fs : (n-1)/fs)';
figure
    
    %Roll
    subplot(3,1,1)
    plot(time , Roll ,'b',DisplayName='No filter',LineWidth=1.5);
    hold on
    plot(time , CompRoll ,'r',DisplayName='Complementary',LineWidth=1.5);
    hold on
    plot(time , KalmanRoll ,'g',DisplayName='Kalman',LineWidth=1.5);
    hold off
    xlabel('t(s)')
    ylabel('Roll')
    legend
    grid on

    %Pitch
    subplot(3,1,2)
    plot(time , Pitch ,'b',DisplayName='No filter',LineWidth=1.5);
    hold on
    plot(time , CompPitch ,'r',DisplayName='Complementary',LineWidth=1.5);
    hold on
    plot(time , KalmanPitch ,'g',DisplayName='Kalman',LineWidth=1.5);
    hold off
    xlabel('t(s)')
    ylabel('Pitch')
    legend
    grid on
    
    %Yaw
    subplot(3,1,3)
    plot(time , Yaw,DisplayName='No filter',LineWidth=1.5);
    hold on
    plot(time , CompYaw ,'r',DisplayName='Complementary',LineWidth=1.5);
    hold on
    plot(time , KalmanYaw ,'g',DisplayName='Kalman',LineWidth=1.5);
    hold off
    xlabel('t(s)')
    ylabel('Yaw')
    legend
    grid on

clear Serial_monitor