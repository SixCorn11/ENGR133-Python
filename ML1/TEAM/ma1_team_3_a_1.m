%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Course Number: ENGR 13300
% Semester: e.g. Spring 2025
%
% Description:
%     Macluarin series as a UDF
%
% Assignment Information:
%     Assignment:     MA1 Team 3
%     Team ID:        SC1-01
%     Author:         Nathaniel Kuo, Kuo149@purdue.edu
%     Date:           11/10/2026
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
%n = int32(input("What is the n value? "));
%x = input("What is the x value? ");
n = 5;
x = 3;
approxresult = 0;
actualv = exp(x);
%% ____________________
%% CALCULATIONS
for i = 0:n
    approxresult = approxresult + x^i/factorial(i);
end
error = ((approxresult - actualv)/(actualv))*100;
%% ____________________
%% OUTPUTS
fprintf("Approximate value: %.2f\n", approxresult)
fprintf("Actual value: %.2f\n", actualv)
fprintf("Error: %.1f\n", error)