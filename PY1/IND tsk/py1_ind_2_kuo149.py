"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    Calculating capacitance of a capacitor using a function.

Assignment Information:
    Assignment:     py1 ind 2
    Team ID:        SC1-01
    Author:         Nathaniel Kuo, kuo149@purdue.edu
    Date:           09/15/2026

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

def main():
    cap1 = float(input("Input the capacitance of the first capacitor [\u03bcF]: "))
    cap2 = m.e**(3)*m.sqrt(5)
    capacitance_total_series = calc_capacitance_series(cap1, cap2)
    capacitance_total_parallel = calc_capacitance_parallel(cap1, cap2)
#header for the output
    print (f"{'Type':<10}{'First':<10}{'Second':<10}{'Total':<10}")
#data output
    print (f"{'Series':<10}{f'{cap1:<.1f}\u03bcF':<10}{f'{cap2:<.1f}\u03bcF':<10}{f'{capacitance_total_series:<.1f}\u03bcF':<10}")
    print (f"{'Parallel':<10}{f'{cap1:<.1f}\u03bcF':<10}{f'{cap2:<.1f}\u03bcF':<10}{f'{capacitance_total_parallel:<.1f}\u03bcF':<10}")
#calculate total capacitance of two capacitors in series 
def calc_capacitance_series (cap1, cap2):
    capacitance_total_series = 1/(1/cap1 + 1/cap2)
    return capacitance_total_series
#calculate the total capacitance of two capacitors in parallel
def calc_capacitance_parallel (cap1, cap2):
    capacitance_total_parallel = cap1 + cap2
    return capacitance_total_parallel
if __name__ == "__main__":
    main()
