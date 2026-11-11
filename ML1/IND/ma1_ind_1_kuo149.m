%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Course Number: ENGR 13300
% Semester: e.g. Spring 2025
%
% Description:
%     Volume stuff
%
% Assignment Information:
%     Assignment:     MA1 ind 1
%     Team ID:        SC1-01
%     Author:         Nathaniel Kuo, kuo149@purdue.edu
%     Date:           11/11/2026
%
% Contributor:
%     Name, login@purdue [repeat for each]
%
%     My contributor(s) helped me:
%     [ ] understand the assignment expectations without
%         telling me how they will approach it.
%     [ ] understand different ways to think about a solution
%         without helping me plan my solution.
%     [ ] think through the meaning of a specific error or
%         bug present in my code without looking at my code.
%     Note that if you helped somebody else with their code, you
%     have to list that person as a contributor here as well.
%
% Academic Integrity Statement:
%     I have not used source code obtained from any unauthorized
%     source, either modified or unmodified; nor have I provided
%     another student access to my code.  The project I am
%     submitting is my own original work.
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%



%% ____________________
%% INITIALIZATION
r = 1.25;
L = 5.5;
hstep = 0.1;
warn = 0.20;
h = 2*r;

%% ____________________
%% CALCULATIONS
Vmax = pi*r^2*L;
Vmin = warn*Vmax;

N = floor(2*r/hstep) + 1;       
volume = zeros(1, N);           
volume(1) = Vmax;                

index = 1;
while volume(index) > Vmin
    index = index + 1;
    h = h - hstep;
    volume(index) = L*(acos((r-h)/r)*r^2 - (r-h)*sqrt(2*r*h - h^2));
end


%% ____________________
%% OUTPUTS
iterations = index - 1;
fprintf('Number of iterations = %d\n', iterations);
fprintf('Remaining volume = %.2f m^3\n', volume(index));
fprintf('Fluid height= %.2f m\n', h);
fprintf('WARNING: The tank is now below 20%% capacity. Please refill.\n');