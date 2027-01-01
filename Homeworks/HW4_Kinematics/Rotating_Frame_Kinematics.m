clc,clear
syms t

P1=[4*t;1;0]+cross([t;-t^2;1/(t+1)],[2*t^2;t;0])
P2=P1+[1;1;1]

P11=diff(P1,t)
P22=cross([t;-t^2;1/(t+1)],P1)
P33=P11+P22


