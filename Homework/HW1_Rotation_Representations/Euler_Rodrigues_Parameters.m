function [r,r0] = Q11_3(R)
    % R: 3x3 rotation matrix
    
    % Calculate vect(R)
    v=0.5.*[R(3,2)-R(2,3); R(1,3)-R(3,1); R(2,1)-R(1,2)];

    % Calculate the natural invariant parameters
    phi = acosd((1 - trace(R)) / 2);
    e = v/sind(phi);

    % Calculate the natural euler rodrigues parameters
    r=sind(phi/2)*e
    r0=cosd(phi/2)
end
