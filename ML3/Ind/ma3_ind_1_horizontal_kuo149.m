function [transformed] = ma3_ind_1_horizontal_kuo149(img_use)
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Course Number: ENGR 13300
% Semester: Fall 2026
%
% Function Call:
% ma3_ind_1_horizontal_kuo149(img_use)
%
% Input Arguments:
%img_use
%
% Output Arguments:
%transformed_h
%
% Description:
%     flip a image horizontaly
%
% Assignment Information:
%     Assignment:     MA3 ind 1
%     Team ID:        SC1-01
%     Author:         Nathaniel Kuo, kuo149@purdue.edu
%     Date:           12/1/2026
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
[rows, col, frame] = size(img_use);

%% ____________________
%% CALCULATIONS
transformed = zeros(rows, col, frame, 'uint8');
for f = 1:frame
    for r = 1:rows
        for c = 1:col
            transformed(r, c, f) = img_use(r, col - c + 1, f);
        end
    end
end

end
%% ____________________
%% FORMATTED TEXT & FIGURE DISPLAYS

%% ____________________
%% COMMAND WINDOW OUTPUT
