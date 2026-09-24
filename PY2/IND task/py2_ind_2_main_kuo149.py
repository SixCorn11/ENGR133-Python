"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    Replace this line with a description of your program.

Assignment Information:
    Assignment:     py2 ind 2 main
    Team ID:        SC1-01
    Author:         Nathnaiel Kuo, kuo149@purdue.edu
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

from py2_ind_2_functions_kuo149 import standard
from py2_ind_2_functions_kuo149 import round
from py2_ind_2_functions_kuo149 import ramp

#984759082437659081347590812735908237ijyhdsakjhvckjlxzhkjlasdghfiupseye7iuwhzxjkmhvcjkzxghu8ewpiqyhasduiofg
def main():
    pooltype = input("Enter the name of the pool to calculate (Standard, Ramp, or Round): ")
    if pooltype == "Standard":
        L1 = float(input("Enter the surface length or radius. "))
        L2 = float(input("Enter the surface width or bottom radius. "))
        Ds = float(input("Enter the shallow end depth. "))
        Dd = float(input("Enter the deep end depth. "))
        volume_gal = standard(L1, L2, Ds, Dd)
    elif pooltype == "Ramp":
        L1 = float(input("Enter the surface length or radius. "))
        L2 = float(input("Enter the surface width or bottom radius. "))
        Ds = float(input("Enter the shallow end depth. "))
        Dd = float(input("Enter the deep end depth. "))
        volume_gal = ramp(L1, L2, Ds, Dd)
    elif pooltype == "Round":
        L1 = float(input("Enter the surface length or radius. "))
        L2 = float(input("Enter the surface width or bottom radius. "))
        Ds = float(input("Enter the shallow end depth. "))
        Dd = float(input("Enter the deep end depth. "))
        volume_gal = round(L1, L2, Ds, Dd)
    else:
        print("Please run the program again and enter a valid pool name.")
        return
    print(f"The volume of the {pooltype} pool with your dimensions is {volume_gal:,.2f} gallons.")
if __name__ == "__main__":
    main()
