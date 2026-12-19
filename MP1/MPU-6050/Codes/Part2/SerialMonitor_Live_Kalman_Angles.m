clc;clear;
close all;

%Serial object

Serial_monitor = serialport('COM3',250000);
configureTerminator(Serial_monitor,'CR/LF');
firstline= double(strsplit(readline(Serial_monitor)));

i=1;
while(1)

    Angles= double(strsplit(readline(Serial_monitor)));

    KalmanRoll(i)  = Angles(7);
    KalmanPitch(i) = Angles(8);
    KalmanYaw(i) = Angles(9); 

    plot(KalmanRoll)
    hold on
    plot(KalmanPitch)
    hold on
    plot(KalmanYaw)    
    hold off

    drawnow;
    i=i+1;
end

clear Serial_monitor