%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Course Number: ENGR 13300
% Semester: e.g. Spring 2025
%
% Description:
%     Writing UDFs
%
% Assignment Information:
%     Assignment:     MA2 Team 3
%     Team ID:        SC1-01
%     Author:         Nathaniel Kuo, kuo149@purdue.edu
%     Date:           11/12/2026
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
data = readmatrix('MA2_Blind_Settings_Data.csv');
SAH = data(:, end);
S = data(1,1);
W = data(1, 2);
a = data(1, 3);
SA = data(1, 4);
A = zeros(size(SAH));
T = zeros(size(SAH));

%% ____________________
%% CALCULATIONS
function [F1] = F1(S, W, psi)
r = S/W;
F1 = 0.5*(1 + r - sqrt(1 + r^2 + 2*r*sind(psi)));
end

function [F2] = F2(S, W, psi)
r = S/W;
F2 = 0.5*(sqrt(1 + r^2 + 2*r*sind(psi)) + sqrt(1 + r^2 - 2*r*sind(psi)) - 2*r);
end

function [F3] = F3(S, W, psi)
r = S/W;
F3 = 0.5*(1 + r - sqrt(1 + r^2 - 2*r*sind(psi)));
end

function [T] = TD(S, W, a, SA, psi, f1, f2, f3)
geos = (W/S)*sind(SA + psi)/cosd(SA);
term1 = 1 - f1*(1 - a);
term2 = f2*(1 - a)^2 * (f3 + f1*f2*(1 - a)) / (1 - f2^2*(1 - a)^2);
T = 1 - geos*(term1 - term2);
end

function [A] = AD(S, W, a, SA, psi, f2)
A = (a*W*sind(SA + psi)) / (S*cosd(SA)*(1 - f2*(1 - a)));
end

for i = 1:length(SAH)
    psi = SAH(i);
    f1 = F1(S, W, psi);
    f2 = F2(S, W, psi);
    f3 = F3(S, W, psi);
    T(i) = TD(S, W, a, SA, psi, f1, f2, f3);
    A(i) = AD(S, W, a, SA, psi, f2);
end

%% ____________________
%% OUTPUTS
figure
    subplot(2 ,1, 1)
        plotting(SAH, A, 'Slant Angle (Degrees)', 'Absorption Value', 'Absorption Value vs. Slat Angle with the Horizontal', 'r');
    subplot(2, 1, 2)
        plotting(SAH, T, 'Slant Angle (Degrees)', 'Transmission Value', 'Transmission Value vs. Slat Angle with the Horizontal', 'g');
function [] = plotting(x, y, xlab, ylab, ttl, col)
    plot(x, y, col)
    xlabel(xlab)
    ylabel(ylab)
    title(ttl)
    grid on
end
