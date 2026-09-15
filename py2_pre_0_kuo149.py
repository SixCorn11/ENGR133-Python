"""
Course Number: ENGR 13300
Semester: e.g. Fall 2026

Description:
    Practicing writing UDFs in python

Assignment Information:
    Assignment:     e.g. 7.2.1 Py1 Team 1 (for Python 1 Team task 1)
    Team ID:        SC1-01
    Author:         Nathaniel Kuo, kuo149@purdue.edu
    Date:           09/14/2026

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

def calc_perform(a, b, c):
    if a > 4:
        result = (a**2 + m.cos(b) - m.log(c))/(b - a*c)
    else: 
        result = (m.sqrt(a + b))/(m.factorial(c) + m.sin(b))
    return result
def main():
    b = 135
    c = 3
    a = float(input("Input a number for the variable a: "))
    result = calc_perform(a, b, c)
    print(f"The result of the function was: {result:.2f}")
if __name__ == "__main__":
    main()