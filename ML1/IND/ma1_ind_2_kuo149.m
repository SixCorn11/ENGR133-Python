%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Course Number: ENGR 13300
% Semester: e.g. Spring 2025
%
% Description:
%     Volume stuff
%
% Assignment Information:
%     Assignment:     MA1 ind 2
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
P = 500000;
rate = 0.07;
years = input("Input the number of years for repayment. ");
%years = 30;

%% ____________________
%% CALCULATIONS
i = rate/12;
n = years*12;
A = P*i*(1+i)^n / ((1+i)^n - 1);

cumTotal = zeros(1,n);
cumPrin  = zeros(1,n);
balance = P;
crossover = 0;

for k = 1:n
    interest = i*balance;
    prinPay  = A - interest;
    balance  = balance - prinPay;

    cumTotal(k) = A*k;
    if k == 1
        cumPrin(k) = prinPay;
    else
        cumPrin(k) = cumPrin(k-1) + prinPay;
    end

    if crossover == 0 && prinPay >= interest
        crossover = k;
    end
end

totalRepaid = A*n;
totalInterest = totalRepaid - P;

%% ____________________
%% OUTPUTS
fprintf('The principal amount is $%d.\n', P);
fprintf('The annual interest rate is %.2f%%.\n', rate*100);
fprintf('The repayment period is %d years.\n', years);
%disp(cumTotal); disp(cumPrin); 
fprintf('The total amount repaid is $%.2f.\n', totalRepaid);
fprintf('The total amount of interest paid is $%.2f.\n', totalInterest);
fprintf('The payments on the principal exceed the payments on the interest after %d months.\n', crossover);