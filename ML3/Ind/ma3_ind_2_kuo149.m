%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Course Number: ENGR 13300
% Semester: Fall 2026
%
% Description:
%     calculating coastline length
%
% Assignment Information:
%     Assignment:     MA3 ind 2
%     Team ID:        SC1-01
%     Author:         Nathaniel Kuo, kuo149@purdue.edu
%     Date:           12/02/2026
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
data = readmatrix("coastline.csv", "NumHeaderLines", 1);
scl_len = data(:,1);
m_len = data(:,2);
scales = [100, 50, 0.001];

%% ____________________
%% CALCULATIONS
log_x = log10(scl_len);
log_y = log10(m_len);

p = polyfit(log_x, log_y, 1);
slope = p(1);
intercept = p(2);

log_pred = polyval(p, log10(scales));
pred_len = 10.^log_pred;
%% ____________________
%% OUTPUTS
subplot(2,2,1)
plot(scl_len, m_len, "Marker","o", "Color", "b", "LineStyle","none")
xlabel("Scale (km)")
ylabel("Length (km)")
title({"Scale Length (km) v. Coast Length (km)", "Linear Scale on Both Axes"})
legend("Data set")
grid off

subplot(2,2,2)
plot(log_x, m_len, "Marker","o", "Color", "b", "LineStyle","none")
xlabel("Scale (km)")
ylabel("Length (km)")
xlim([-2, 3])
xticks(-2:3)
xticklabels({'10^{-2}', '10^{-1}', '10^{0}', '10^{1}', '10^{2}', '10^{3}'})
ylim([0, 12000])
title({"Scale Length (km) v. Coast Length (km)", "Log Scale on X-Axis"})
legend("Data set")
grid off

subplot(2,2,3)
plot(scl_len, log_y, "Marker","o", "Color", "b", "LineStyle","none")
xlabel("Scale (km)")
ylabel("Length (km)")
ylim([3, 5])
yticks(3:5)
yticklabels({'10^{3}', '10^{4}', '10^{5}'})
title({"Scale Length (km) v. Coast Length (km)", "Log Scale on Y-Axis"})
legend("Data set")
grid off

subplot(2,2,4)
plot(log_x, log_y, "Marker","o", "Color", "b", "LineStyle","none")
hold on
plot(log_x, polyval(p, log_x), "LineStyle","-", "Color", "r")
hold off

xlabel("Scale (km)")
ylabel("Length (km)")
xlim([-2, 3])
xticks(-2:3)
xticklabels({'10^{-2}', '10^{-1}', '10^{0}', '10^{1}', '10^{2}', '10^{3}'})
ylim([3, 5])
yticks(3:5)
yticklabels({'10^{3}', '10^{4}', '10^{5}'})
title({"Scale Length (km) v. Coast Length (km)", "Log Scale on Both Axis"})
legend("Data set", "Linear Regression")
grid off

fprintf("Linear Regression Equation (log-log):\n")
fprintf("log10(Length) = %.4f * log10(Scale) + %.4f\n\n", slope, intercept)

fprintf("Predicted Coastline Lengths:\n")
fprintf("Scale = 100 km: %.2f km\n", pred_len(1))
fprintf("Scale = 50 km: %.2f km\n", pred_len(2))
fprintf("Scale = 0.001 km: %.2f km\n", pred_len(3))
