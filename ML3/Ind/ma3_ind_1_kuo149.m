%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Course Number: ENGR 13300
% Semester: Fall 2026
%
% Description:
%     using matlab image functions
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
img = imread("block.png");

%% ____________________
%% CALCULATIONS
Grey = rgb2gray(img);

%menu
msg = "Which image would you like to use?";
opts = ["Color", "Grey"];
%choice1 = menu(msg, opts);
choice1 = 1;
if choice1 == 1
    img_use = img;
else 
    img_use = Grey;
end

msg = "Please select a direction to flip.";
opts = ["Horizontal", "Vertical", "Diagonal"];
%choice2 = menu(msg, opts);
choice2 = 1;
switch choice2
    case 1 
        transformed = ma3_ind_1_horizontal_kuo149(img_use);
    case 2 
        transformed = ma3_ind_1_vertical_kuo149(img_use);
    case 3
        transformed = ma3_ind_1_diagonal_kuo149(img_use);
end

%% ____________________
%% OUTPUTS
figure(1)
imshow ML3\Ind\block.png 
title("Color Original Image")

figure(2)
imshow(Grey)
title("Grayscale Original Image")

figure(3)
imshow(transformed)
title("Image Flipped "+ opts(choice2))