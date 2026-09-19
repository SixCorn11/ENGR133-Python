"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    Replace this line with a description of your program.

Assignment Information:
    Assignment:     py2 team 3 main
    Team ID:        SC1 - 01
    Author:         Ty Lazar, tlazar@purdue.edu
    Date:           09/17/2026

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

""" Write any import statements here (and delete this line)."""
from py2_team_3_mass_1 import calc_mass
from py2_team_3_volume_1 import calc_volume
from py2_team_3_escape_velocity_1 import calc_escape_velocity
def main():
    G = 6.6743 * 10 ** -11
    density = float(input("Enter the average density of the planet: "))
    radius = float(input("Enter the radius of the planet: "))
    V = calc_volume(radius)
    m = calc_mass(density, V)
    v_e = calc_escape_velocity(G, m, radius)
    if v_e is None:
        v_e = 0 # Set v_e to 0 if it was not calculated due to invalid input
    print(f"For a planet with radius {radius/1000:,.1f} km and density {density:,.2f} kg/m^3, the estimated escape velocity is {v_e:,.2f} m/s")

if __name__ == "__main__":
    main()