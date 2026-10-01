"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    Math function, eastimeateing somee funny math function with python

Assignment Information:
    Assignment:     py3 ind 2
    Team ID:        SC1-01
    Author:         Nathaniel Kuo, kuo149@purdue.edu
    Date:           09/30/2026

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
import numpy as np
def calc_Maclaurin(Ll, Ul, Conv_num, max_terms):
    total = 0.0
    prev_rounded = None
    same_count = 0

    for n in range(max_terms):
        k = 2 * n + 1
        term = (-1) ** n * (np.power(Ul, k) - np.power(Ll, k)) / (k * m.factorial(k))
        total += term

        print(f"n = {n}: sum = {total:.{Conv_num}f}") #sanaslkd;jfa;lksd jfplkasdjfm opiqweyunhr uiyfcauiybfuiaosynf cuipaynfuiaosdcfypaiudcb fyaiuosydfcb anujkxhfgvjlkadsghflajksdgfajhsldfgasjhkdfgaskjhfgasjkhdfgsakjhdfgasjhkfgaskjhdgaskjhdfgasjkhdfgasdjkyhg
        rounded = round(total, Conv_num)
        if rounded == prev_rounded:
            same_count += 1
        else:
            same_count = 1          # this value is the first of a new run
        prev_rounded = rounded

        if same_count == 3:
            print(f"The integral from {Ll} to {Ul} is estimated to be {rounded:.{Conv_num}f}.")
            print(f"Total number of terms: {n + 1}")
            return

    print(f"Error: The approximation did not converge to {Conv_num} decimal places with only {max_terms} terms.")



def main():
    Ll = float(input("Enter the lower limit of integration: "))
    Ul = float(input("Enter the upper limit of integration: "))
    Conv_num = int(input("Enter the number of decimal places for convergence: "))
    if Conv_num <= 0:
        print("Error: Input a positive integer")
        return
    max_terms = int(input("Enter the maximum number of terms: "))
    if max_terms <= 0:
        print("Error: Input a positive integer")
        return
    print("\nApproximations:")
    calc_Maclaurin(Ll, Ul, Conv_num, max_terms)
if __name__ == "__main__":
    main()
