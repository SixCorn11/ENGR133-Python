"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    setting varibles and doing math with them

Assignment Information:
    Assignment:     Py1 pre task 0
    Team ID:        SC1
    Author:         Nathaniel Kuo, Kuo149@purdue.edu
    Date:           09/07/2026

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

import math

def main():
    a = 107
    b = 7
    c = 12.3
    result =((c**2)-(math.sin(b)**2))
    print(f"equation 1: {result:.3f}")
    result =((math.factorial(b))*(math.cos(math.pi/c)-a))
    print(f"equation 2: {result:.3f}")
    result =((c**(math.pi*math.e)*math.asin(math.sqrt(3)/2))/(a**math.e*b))
    print(f"equation 3: {result:.3f}")


if __name__ == "__main__":
    main()
