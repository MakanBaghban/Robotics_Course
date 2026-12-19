clc;clear;
close all;

%Serial object

Serial_monitor = serialport('COM3',250000);
configureTerminator(Serial_monitor,'CR/LF');
firstline= double(strsplit(readline(Serial_monitor)));

i=1;
while(1)

    Quaternion = double(strsplit(readline(Serial_monitor)));

     w(i) = Quaternion(1);
     x(i) = Quaternion(2);
     y(i) = Quaternion(3);
     z(i) = Quaternion(4);

    plot(w)
    hold on
    plot(x)
    hold on
    plot(y)   
    hold on
    plot(z) 
    hold off

    drawnow;
    i=i+1;
end

clear Serial_monitor