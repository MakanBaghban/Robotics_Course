clc;clear;
close all;

%Serial object

Serial_monitor = serialport('COM3',250000);
configureTerminator(Serial_monitor,'CR/LF');
firstline= double(strsplit(readline(Serial_monitor)));

i=1;
while(1)

    Angles= double(strsplit(readline(Serial_monitor)));

    Roll(i)  = Angles(1);
    Pitch(i) = Angles(2);
    Yaw(i) = Angles(3); 

    plot(Roll)
    hold on
    plot(Pitch)
    hold on
    plot(Yaw)    
    hold off

    drawnow;
    i=i+1;
end

clear Serial_monitor