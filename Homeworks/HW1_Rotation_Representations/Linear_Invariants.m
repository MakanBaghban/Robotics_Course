function [q1,q2,q3,q0] = Q11_2(R)
    % R: 3x3 rotation matrix
    
    % Calculate vect(R)
    v=0.5.*[R(3,2)-R(2,3); R(1,3)-R(3,1); R(2,1)-R(1,2)];

    % Calculate the natural invariant parameters
    phi = acosd((1 - trace(R)) / 2);
    e = v/sind(phi);

    % Calculate the natural euler parameters
    q=sind(phi)*e;
    q1=q(1,1)
    q2=q(2,1)
    q3=q(3,1)
    q0=cosd(phi)
end
