%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Course Number: ENGR 13300
% Semester: e.g. Spring 2025
%
%  Description:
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
%x = input("Enter the value of x: ");
x = 3;
%targeterror = input("Enter the target error threshold percentage: ");
targeterror = 5;
actualv = exp(x);
error = inf;
n = 0;
approxresult = 0;
%% ____________________
%% CALCULATIONS
while error > targeterror
    approxresult = approxresult + x^n/factorial(n);
    error = ((actualv - approxresult)/(actualv))*100;
    n = n + 1;
end
    

%% ____________________
%% OUTPUTS
fprintf("Target error threshold: %.0f%%\n", targeterror)
fprintf("Actual value: %.2f\n", actualv)
fprintf("Terms needed: %.d\n", n)
fprintf("Approximate value: %.2f\n", approxresult)