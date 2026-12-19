clc;clear;
close all;

%Serial object

Serial_monitor = serialport('COM3',250000);
configureTerminator(Serial_monitor,'CR/LF');
firstline= double(strsplit(readline(Serial_monitor)));

i=1;
while(1)

    Angles= double(strsplit(readline(Serial_monitor)));

    CompRoll(i)  = Angles(4);
    CompPitch(i) = Angles(5);
    CompYaw(i) = Angles(6); 

    plot(CompRoll)
    hold on
    plot(CompPitch)
    hold on
    plot(CompYaw)    
    hold off

    drawnow;
    i=i+1;
end

clear Serial_monitor