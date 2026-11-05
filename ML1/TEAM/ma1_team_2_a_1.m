%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Course Number: ENGR 13300
% Semester: e.g. Spring 2025
%
% Description:
%     Matlab operations 
%
% Assignment Information:
%     Assignment:     MA1 Team 2
%     Team ID:        SC1-01
%     Author:         Nathaniel Kuo, Kuo149@purdue.edu
%     Date:           11/05/2026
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

Cvector = [1, 2];

Aarray = [1, 2; 3, 4];

Barray = [1, 0; -1, 4];

Carray = [1, 2; 3, 4; 5, 6];

Darray = [0, 0, 1; 3, 5, -5; 1, 0, 1];

%% ____________________
%% CALCULATIONS

Ans_A = Aarray >= Barray

Ans_B = Aarray .* Barray ~= 1

Ans_C = Barray < (Aarray - Ans_B) <= (Ans_B < 1) * 3

%Ans_D = Barray > Carray

Ans_E = [Barray; Cvector] == Carray

Ans_F = any(Aarray) + any(Barray)

Ans_G = all(Aarray) + all(Barray)

Ans_H = all(Carray > 1)

Ans_I = all(any(Barray < -1))+any(all(Darray))

Ans_J = find(Barray).^(find(Carray > 5))

Ans_K = find(any(Darray == 1))

%% ____________________
%% OUTPUTS
%{
fprintf('Ans_A = %s\n', mat2str(Ans_A));
fprintf('Ans_B = %s\n', mat2str(Ans_B));
fprintf('Ans_C = %s\n', mat2str(Ans_C));
fprintf('Ans_D = %s\n', mat2str(Ans_D));
fprintf('Ans_E = %s\n', mat2str(Ans_E));
fprintf('Ans_F = %s\n', mat2str(Ans_F));
fprintf('Ans_G = %s\n', mat2str(Ans_G));
fprintf('Ans_H = %s\n', mat2str(Ans_H));
fprintf('Ans_I = %s\n', mat2str(Ans_I));
fprintf('Ans_J = %s\n', mat2str(Ans_J));
fprintf('Ans_K = %s\n', mat2str(Ans_K));
%}