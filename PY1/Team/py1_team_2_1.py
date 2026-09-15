"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    Random number chooser for a summer thing.

Assignment Information:
    Assignment:     py1 team2
    Team ID:        SC1-01
    Author:         Nathnaiel Kuo, kuo149@purdue.edu
    Date:           9/10/2026

Contributors:
    Kevin Purnomo, kpurnomo@purdue.edu
    Suhas Pendru, spendru@purdue.edu
    Ty Lazar, tlazar@purdue.edu

    My contributor(s) helped me:
    [x] understand the assignment expectations without
        telling me how they will approach it.
    [x] understand different ways to think about a solution
        without helping me plan my solution.
    [x] think through the meaning of a specific error or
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
import random
from fractions import Fraction

def main():
#generating the random numbers
    random.seed(int(input("Enter the seed: ")))
    num1 = random.uniform(0,100)
    num2 = random.uniform(10,50)
    num3 = random.uniform(20,40)
    num4 = random.uniform(100,200) 
#adding decimals 
    decimal_sum = round(num1 + num2 + num3 + num4, 3)
#setting fraction denominators
    frac1 = Fraction(str(round(num1, 3)))
    frac2 = Fraction(str(round(num2, 3)))
    frac3 = Fraction(str(round(num3, 3)))
    frac4 = Fraction(str(round(num4, 3)))
#add the fractions
    fraction_sum = (frac1 + frac2 + frac3 + frac4).limit_denominator(1000)
#display results 
    print(f"First Random Number : {num1:.3f}")   
    print(f"Second Random Number : {num2:.3f}")
    print(f"Third Random Number : {num3:.3f}")
    print(f"Fourth Random Number : {num4:.3f}")
    print(f"Sum from decimals : {num1:.3f} + {num2:.3f} + {num3:.3f} + {num4:.3f} = {decimal_sum}")
    print(f"Sum from fractions : {frac1} + {frac2} + {frac3} + {frac4} = {fraction_sum}")
if __name__ == "__main__":
    main()
