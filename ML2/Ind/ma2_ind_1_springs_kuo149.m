function [wire_length, spring_mass] = ma2_ind_1_springs_kuo149(diameters, coils)
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Course Number: ENGR 13300
% Semester: Fall 2026
%
% Function Call:
%[wire_length, spring_mass] = ma2_ind_1_springs_kuo149(diameters, coils)
%
% Input Arguments:
% diameters, coils
%
% Output Arguments:
% wire_length, spring_mass
%
% Description:
%     spring math
%
% Assignment Information:
%     Assignment:     MA2 ind 1
%     Team ID:        SC1-01
%     Author:         nathaniel Kuo, Kuo149@purdue.edu
%     Date:           11/18/2026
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
density = 7.861; %g/cm^3
% diameters = [10, 12];
% coils = 10;

%% ____________________
%% CALCULATIONS
if numel(diameters) ~= 2 || ~isscalar(coils)
    fprintf('Inputs have incorrect dimensions\n')
    wire_length = -110;
    spring_mass = -110;
elseif diameters(1) > 0.95 * diameters(2)
    fprintf('The inner diameter value is larger than allowed\n')
    wire_length = -27;
    spring_mass = -27;
elseif any(diameters < 2.5 | diameters > 30)
    fprintf('Diameter values must be between 2.5 and 30 cm, inclusive\n')
    wire_length = -99;
    spring_mass = -99;
elseif coils < 4
    fprintf('The spring must have at least 4 coils\n')
    wire_length = -78;
    spring_mass = -78;
else
    wire_length = pi * coils * (diameters(2) + diameters(1)) / 2;
    spring_mass = density * wire_length * (diameters(2) - diameters(1))^2;
end

%% ____________________
%% FORMATTED TEXT & FIGURE DISPLAYS
fprintf('Wire length: %.2f cm\n', wire_length)
fprintf('Spring Mass: %.2f g\n', spring_mass)

%% ____________________
%% COMMAND WINDOW OUTPUT
% Case 1
% Wire length: 345.58 cm
% Spring Mass: 10866.27 g
% Case 2
% Wire length: 51.84 cm
% Spring Mass: 101.87 g
% Case 3
% The spring must have at least 4 coils
% Wire length: -78.00 cm
% Spring Mass: -78.00 g
% Case 4
% Inputs have incorrect dimensions
% Wire length: -110.00 cm
% Spring Mass: -110.00 g
% Case 5
% The inner diameter value is larger than allowed
% Wire length: -27.00 cm
% Spring Mass: -27.00 g
% Case 6
% The inner diameter value is larger than allowed
% Wire length: -27.00 cm
% Spring Mass: -27.00 g
% Case 7
% Diameter values must be between 2.5 and 30 cm, inclusive
% Wire length: -99.00 cm
% Spring Mass: -99.00 g