"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    reading a csv and making plots=. 9oiauyh

Assignment Information:
    Assignment:     py4 pre 0
    Team ID:        SC1-01
    Author:         Nathaniel kuo, kuo149@purdue.edu
    Date:           09/28/2026

Contributors:
    Name, login@purdue [repeat for each]

    My contributor(s) helped me:
    [ ] understand the assignment expectations without
        telling me how they will approach it.
    [ ] understand different ways to think about a solution
        without helping me plan my solution.
    [ ] think through the meaning of a specific error or
        bug present in my code without looking at my code.
    Note that if you helped somebody else with their code, you
    have to list that person as a contributor here as well.

Academic Integrity Statement:
    I have not used source code obtained from any unauthorized
    source, either modified or unmodified; nor have I provided
    another student access to my code.  The project I am
    submitting is my own original work.
"""

import matplotlib.pyplot as plt
import csv 

def main():
    days, quantity, price = [], [], [] #klajflka;jdflk;ajx;lkj,xvnmklasehdjfgoiaeujhfoiaxdfjuhaoisdjfaoisujf oaisdjfoaisdj faiskdfhj kajfklasdfjakl;sdmflkasdufn adskhfkjasdfhajsdhf nasjkhfnasdkjfhsadkljdfhlskadf,mjlka'sdjfl;kajfklasd;jflka;sdjflak;sdfjoieuwj9ipo;uweoi;lkajxflkas;djfl;aksdfjalsk;djflaksdfjal;ksdfj;alsdjfalk;sdfj;laksdjf;lak
    with open ('py4_pre_0_data.csv', "r") as f:
        read = csv.reader(f)
        for i in read:
            days.append(int(i[0]))
            quantity.append(float(i[1]))
            price.append(float(i[2]))
    dollar_volume = []
    for i in range(len(quantity)):
        dollar_volume.append(quantity[i] * price[i])
    with open('py4_pre_0_kuo149.csv', "w", newline='') as f:
        writer = csv.writer(f)
        for i in range(len(days)):
            writer.writerow([days[i], dollar_volume[i]])
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize = (12, 5))
    ax1.plot(days, price, color='blue', marker='o', label='Price')
    ax1.set_title('Price vs Time')
    ax1.set_xlabel('Time (days)')
    ax1.set_ylabel('Price (USD)')
    ax1.grid(True)
    ax1.legend()

    ax2.bar(days, dollar_volume, color='red', label='Dollar Volume')
    ax2.set_title('Dollar Volume vs Time')
    ax2.set_xlabel('Time (days)')
    ax2.set_ylabel('Dollar Volume (USD)')
    ax2.set_ylim(0, 3000)   
    ax2.grid(True)
    ax2.legend()

    fig.suptitle('Finacial Data Analysis')
    plt.tight_layout()
    plt.show()
if __name__ == "__main__":
    main()
