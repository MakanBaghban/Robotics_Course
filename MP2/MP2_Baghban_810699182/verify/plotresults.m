close all
figure(1)
% plot(out.f1.Time,out.f1.Data);
plot(0:Ts_M:tf,TAU(1,:));
xlabel('t (s)')
ylabel('F1 (N)')

figure(2)
% plot(out.tau2.Time,out.tau2.Data);
plot(0:Ts_M:tf,TAU(2,:));
xlabel('t (s)')
ylabel('\tau2 (N.m)')

figure(3)
% plot(out.tau3.Time,out.tau3.Data);
plot(0:Ts_M:tf,TAU(3,:));
xlabel('t (s)')
ylabel('\tau3 (N.m)')

figure(4)
% plot(out.f4.Time,out.f4.Data);
plot(0:Ts_M:tf,TAU(4,:));
xlabel('t (s)')
ylabel('F4 (N)')