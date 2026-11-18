function ma3_team_3_1(numSwimmers, hasDiveboard)
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Course Number: ENGR 13300
% Semester: e.g. Spring 2025
%
% Function Call:
%ma3_team_3_1(numSwimmers, hasDiveboard)
%
% Input Arguments:
%(numSwimmers, hasDiveboard)NumSwimmers>0, hasDiveboard = 1 or 0
%
% Output Arguments:
%none
%
% Description:
%     swimmer function
%
% Assignment Information:
%     Assignment:     MA3 team 3
%     Team ID:        SC1-01
%     Author:         Nathaniel Kuo, kuo149@purdue.edu
%     Date:           11/17/2026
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
data = readmatrix("pool_data.csv", 'NumHeaderLines', 1);

%numSwimmers = input("Number of swimmers ");
%hasDiveboard = input("diveboard? ");
numSwimmers = 195;
hasDiveboard = 1;

Poolcap = data(:,1);
Depth = data(:,2);
Length = data(:,3);
Width = data(:,4);

SAswim = 25;
mindivedepth = 10;
minrecirc = 3;
flowrate = 15;

if ~isscalar(numSwimmers) || numSwimmers <= 0 || numSwimmers ~= round(numSwimmers)
    fprintf("The number of swimmers must be a scalar whole number greater than zero.\n")
    return
end
if ~isscalar(hasDiveboard) || ~(hasDiveboard == 1 || hasDiveboard == 0)
    fprintf("Enter 1 if diving is allowed or a 0 if diving is not allowed.\n")
    return
end


%% ____________________
%% CALCULATIONS
poolA = Length .* Width;
reqA = numSwimmers * SAswim;
fits = poolA >= reqA & (hasDiveboard == 0 | Depth >= mindivedepth);
minCap = min(Poolcap(fits));

if reqA > max(poolA)
    fprintf("The number of swimmers exceeds the largest pool size. Select a smaller number of swimmers.\n")
    return
end

idx = find(Poolcap == minCap, 1); 
L = Length(idx);  
W = Width(idx);  
D = Depth(idx);
pumpGPM   = minCap * minrecirc / (24*60);
numInlets = ceil(pumpGPM / flowrate);
maxSwim = floor(poolA(idx) / SAswim);




%% ____________________
%% FORMATTED TEXT & FIGURE DISPLAYS
fprintf("The selected pool volume is %d gallons.\n", minCap)
fprintf("The maximum number of swimmers who can use the pool at one time is %d.\n", maxSwim)
fprintf("The minimum pumping capacity is %.1f gal/min.\n", pumpGPM)
fprintf("The pool requires %d inlets to circulate the water.\n", numInlets)
end
%% ____________________
%% COMMAND WINDOW OUTPUT
% >> ma3_team_3_1(195, 1)
% The selected pool volume is 254000 gallons.
% The maximum number of swimmers who can use the pool at one time is 243.
% The minimum pumping capacity is 529.2 gal/min.
% The pool requires 36 inlets to circulate the water.

% >> ma3_team_3_1(80, 0)
% The selected pool volume is 120000 gallons.
% The maximum number of swimmers who can use the pool at one time is 108.
% The minimum pumping capacity is 250.0 gal/min.
% The pool requires 17 inlets to circulate the water.
% 
% >> ma3_team_3_1([100 200], 1)
% The number of swimmers must be a scalar whole number greater than zero.
% 
% >> ma3_team_3_1(-50, 1)
% The number of swimmers must be a scalar whole number greater than zero.
% 
% >> ma3_team_3_1(45.5, 1)
% The number of swimmers must be a scalar whole number greater than zero.
% 
% >> ma3_team_3_1(600, 1)
% The number of swimmers exceeds the largest pool size. Select a smaller number of swimmers.
% 
% >> ma3_team_3_1(100, 2)
% Enter 1 if diving is allowed or a 0 if diving is not allowed.
% 
% >> ma3_team_3_1(100, [0 1])
% Enter 1 if diving is allowed or a 0 if diving is not allowed.
