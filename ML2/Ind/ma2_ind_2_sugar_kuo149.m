%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Course Number: ENGR 13300
% Semester: e.g. Spring 2025
%
% Description:
%     Vectors
%
% Assignment Information:
%     Assignment:     MA2 ind 1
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
data = readmatrix("Sucrose_Data.csv", 'NumHeaderLines', 1);
time_min = data(:,1);
conc1 = data(:,2);
conc2 = data(:,3);
conc3 = data(:,4);

idx1 = find(time_min == 1);
idx2 = find(time_min == 10);

t_model = linspace(1, 60, 200);
c_model = 0.5867 * exp(-0.060 * t_model);
c_model_at_data = 0.5867 * exp(-0.060 * time_min);

%% ____________________
%% CALCULATIONS
mean_conc = mean([conc1 conc2 conc3], 2);
std_conc  = std([conc1 conc2 conc3], 0, 2);

slope_t1    = ma2_ind_2_secantline_kuo149(time_min, conc1, idx1, idx2);
slope_t2    = ma2_ind_2_secantline_kuo149(time_min, conc2, idx1, idx2);
slope_t3    = ma2_ind_2_secantline_kuo149(time_min, conc3, idx1, idx2);
slope_model = ma2_ind_2_secantline_kuo149(time_min, c_model_at_data, idx1, idx2);


%% ____________________
%% OUTPUTS
figure(1)
plot(time_min, conc1, 's', time_min, conc2, 'o', time_min, conc3, '^')
hold on
plot(t_model, c_model, 'k-')
hold off
title('Relationship between sucrose concentration and time')
xlabel('Time (min)')
ylabel('Concentration (M)')
legend('Data - Test 1', 'Data - Test 2', 'Data - Test 3', 'Model')
grid on

figure(2)
plot(t_model, c_model, 'k-')
hold on
errorbar(time_min, mean_conc, std_conc, 'r*')
hold off
title('Mean sucrose concentration over time with error bars')
xlabel('Time (min)')
ylabel('Concentration (M)')
legend('Model', 'Average Tests')
grid on

%% ____________________
%% TEXT DISPLAY
fprintf('Average sucrose concentration (M)/min in 1st 10 minutes of test:\n')
fprintf('Test 1: %.4f M/min\n', slope_t1)
fprintf('Test 2: %.4f M/min\n', slope_t2)
fprintf('Test 3: %.4f M/min\n', slope_t3)
fprintf('Model:  %.4f M/min\n', slope_model)