%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Course Number: ENGR 13300
% Semester: e.g. Spring 2025
%
% Description:
%     various stuff in matlab
%
% Assignment Information:
%     Assignment:     
%     Team ID:        SC1-01
%     Author:         Nathaniel Kuo, Kuo149@purdue.edu
%     Date:           11/02/2026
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
a = 5;
b = 1;
c = 2;
%% ____________________
%% CALCULATIONS
A = a * b^4 + tan(c);
B = (pi / c - factorial(b)) + a / 15;
C = b^5 + c / 4 + asin(1);

%% ____________________
%% OUTPUTS
fprintf('The result to the first calculation is %.3f\n', A)
fprintf('The result to the first calculation is %.3f\n', B)
fprintf('The result to the first calculation is %.3f\n', C)

%% ____________________
%% VECTORS & MATRICES
v1 = [1, 17, 4];
m1 = [4, 6, 19; 3, 52, 6; 7, 9, 14];
v1(2) = 8;
m1(1, :) = v1;

%% ____________________
%% OUTPUTS
fprintf('v1 =\n\n')
fprintf('%6d%6d%6d\n', transpose(v1))

fprintf('m1 =\n\n')
fprintf('%6d%6d%6d\n', transpose(m1))

%% ____________________
%% WHILE LOOP INITIALIZATION
x = 0;

%% ____________________
%% FOR LOOP INITIALIZATION
k = linspace(1, 10, 5);

%% ____________________
%% WHILE LOOP CALCULATIONS
while x <= 10
    y = (x * 40 + 5);
    fprintf('The value of x = %d. The value of y = %d.\n', x, y)
    x = x + 1;
end

%% ____________________
%% FOR LOOP CALCULATIONS
for i = k
    s = i * 2;
    fprintf('s = %.2f\n', s);
end