function R = Q11_4_1(params)
    %Extract Euler-Rodrigues parameters
    axis = params(1:3);
    angle = params(4);
    
    %Check for singularity
    if abs(angle - pi) < eps
        R = eye(3); %Identity matrix as an approximation
    else
        %Compute rotation matrix using standard Euler-Rodrigues formula
        k=axis/norm(axis);
        K=[0,-k(3),k(2);k(3),0,-k(1);-k(2),k(1),0];
        R=eye(3) + sin(angle)*K + (1-cos(angle))*(K^2);
    end
end
