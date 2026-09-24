"""
Course Number: ENGR 13300
Semester: fall 2026

Description:
    functions for volume in gal

Assignment Information:
    Assignment:     fun
    Team ID:        SC1-01
    Author:         Nathaniel Kuo, kuo149@purdue.edu
    Date:           9/23/2026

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

def standard(L1, L2, Ds, Dd):
    if L1 < 0 or L2 < 0 or Ds < 0 or Dd < 0:
        print("Please enter valid dimensions.")
        return None
    else: 
        area = L1 * Ds + (2 * L1 / 3) * (Dd - Ds) / 2
        volume_ft3 = area * L2
        volume_gal = volume_ft3 * 1728 / 231
        return volume_gal

def ramp(L1, L2, Ds, Dd):
    if L1 < 0 or L2 < 0 or Ds < 0 or Dd < 0:
            print("Please enter valid dimensions.")
            return None
    else:
        sec1 = (L1 / 3) * Ds / 2
        sec2 = (L1 / 3) * Ds
        sec3 = (L1 / 3) * (Ds + Dd) / 2
        area = sec1 + sec2 + sec3
        volume_ft3 = area * L2
        volume_gal = volume_ft3 * 1728 / 231
        return volume_gal
def round(L1, L2, Ds, Dd):
    if L1 < 0 or L2 < 0 or Ds < 0 or Dd < 0:
        print("Please enter valid dimensions.")
        return None
    else:
        cylinder = m.pi * L1**2 * Ds
        frustum = (m.pi * (Dd - Ds) / 3) * (L1**2 + L1 * L2 + L2**2)
        volume_ft3 = cylinder + frustum
        volume_gal = volume_ft3 * 1728 / 231
        return volume_gal