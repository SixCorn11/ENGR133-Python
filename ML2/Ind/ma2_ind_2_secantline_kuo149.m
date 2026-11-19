function slope = ma2_ind_2_secantline_kuo149(time, conc, idx1, idx2)
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Course Number: ENGR 13300
% Semester: Fall 2026
%
% Function Call:
%ma2_ind_2_secantline_kuo149(time, conc, idx1, idx2)
%
% Input Arguments:
%time, conc, idx1, idx2
% Output Arguments:
%slope
%
% Description:
%     Vectors
%
% Assignment Information:
%     Assignment:     MA2 ind 2
%     Team ID:        SC1-01
%     Author:         Nathaniel kuo, kuo149@purdue.edu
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

%% ____________________
%% CALCULATIONS
slope = (conc(idx2) - conc(idx1)) / (time(idx2) - time(idx1));
end
%% ____________________
%% FORMATTED TEXT & FIGURE DISPLAYS

%% ____________________
%% COMMAND WINDOW OUTPUT
