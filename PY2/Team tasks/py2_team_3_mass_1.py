"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    Calculating the mass of a planet given its average density and volume.

Assignment Information:
    Assignment:     14.2.3 Py2 Team 3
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



def calc_mass(density, volume):
    # Calculates mass of a planet given its density and volume.
    # Parameters:
    # density (float): The average density of the planet in kg/m^3.
    # volume (float): The volume of the planet in m^3.
    # Returns:
    # float: The mass of the planet in kg.
    m = density * volume
    return m