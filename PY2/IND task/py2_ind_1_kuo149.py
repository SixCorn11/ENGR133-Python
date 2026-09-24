"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    Making a UDF to check safety of Co2 pressure and temperature 

Assignment Information:
    Assignment:     py2 ind 1
    Team ID:        SC1-01
    Author:         Nathaniel Kuo, Kuo149@purdue.edu
    Date:           09/23/2026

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

import math as m 

def check_status(temp, pressure):
    #COnstants to look atlkasdjf alkjsdhfnlkjasdhfk;jsadhfsakldjxhfkjlasdhfsadjklhfsadkjfhaslkhawe9o8pipuyhipuasdhfpiuasdhfpuiasehy
    max_temp = 344.14
    co2_crit_temp = 304.2
    co2_crit_pressure = 73.8
    max_pressure = 137

    if temp == co2_crit_temp and pressure == co2_crit_pressure:
        print("CO2 is at the critical point.")
    else:
        if temp < co2_crit_temp:
            print("CO2 is below the critical temperature.")
            print(f"Increase the temperature by at least {co2_crit_temp - temp:.2f} Kelvin.")
        elif temp >= 0.95 * max_temp:
            print("Warning! Reduce the temperature!")
            print(f"Decrease the temperature by at least {temp - 0.95 * max_temp:.2f} Kelvin.")
        else:
            print("Temperature is within safe operating conditions.")
        if pressure < co2_crit_pressure:
            print("CO2 is below the critical pressure.")
            print(f"Increase the pressure by at least {co2_crit_pressure - pressure:.2f} bar.")
        elif pressure >= 0.95 * max_pressure:
            print("Warning! Reduce the pressure!")
            print(f"Decrease the pressure by at least {pressure - 0.95 * max_pressure:.2f} bar.")
        else:
            print("Pressure is within safe operating conditions.")


def main():
    temp = float(input("Enter the temperature of carbon dioxide in Kelvin: "))
    if temp < 0:
        print("Error: Please enter a valid temperature.")
        return
    pressure = float(input("Enter the pressure of carbon dioxide in bar: "))
    if pressure < 0:
        print("Error: Please enter a valid pressure.")
        return
    check_status(temp, pressure)


if __name__ == "__main__":
    main()
