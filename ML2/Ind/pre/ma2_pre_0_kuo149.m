function [] = ma2_pre_0_kuo149()

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Course Number: ENGR 13300
% Semester: e.g. Spring 2025
%
% Function Call:
% ma2_pre_0_kuo149(), plotting(x, y)
%
% Input Arguments:
% x, y, none
%
% Output Arguments:
% none
%
% Description:
%     UDF in matlab with a plot
%
% Assignment Information:
%     Assignment:     MA2 pre 0
%     Team ID:        SC1-01
%     Author:         Nathaniel Kuo, kuo149@purdue.edu
%     Date:           11/09/2026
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
x = linspace(-10, 10, 20);
y = x.^2;

%% ____________________
%% CALCULATIONS
plotting(x ,y);
end
function [] = plotting(x, y)
    plot(x, y, 'b--o')
    xlabel('This is the X-Axis')
    ylabel('This is the Y-Axis')
    title('My Practice Plot')
    grid on
end

%% ____________________
%% FORMATTED TEXT & FIGURE DISPLAYS

%% ____________________
%% COMMAND WINDOW OUTPUT
