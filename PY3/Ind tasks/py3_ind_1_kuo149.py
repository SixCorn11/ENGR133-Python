"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    using a function to return a genemo type based off user selection
#kjasdhfg a;klsdhjf;lkasdjfsadlfjasl;kdfjals;kdjfalskdjflaksjdflkasjdflkasdjflaks;dfjalsd;kfjalsk;djf
Assignment Information:
    Assignment:     py3 ind 1
    Team ID:        SC1-01
    Author:         Nathaniel Kuo, kuo149@purdue.edu
    Date:           09/30/26

Contributors:
    `Name, login@purdue [repeat for each]`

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

import csv 
import numpy as np
#jasd;lkfjalsdjfaslkjfalksdjfla;ksjlkxzjnm,nva;ksdjhgfalksdhjfgaoiuyhewaiopuyhasiou8dfhyi lahl.zadf adsf asedrtfadsgfasdfaasdfjlaksd;jfa;lksdfja;lskdfj;alskdfj;lkasdfja;lksdfjasl;kdfja;lskdfjasl;kdfjaslk;djfaslk;dfj

def main():
    again = "y"
    data = np.genfromtxt("list_of_features.csv", delimiter=",", dtype=str)
    data_dict = {}
    feature = None
    for row in data[1:, :]:
        feature = row[0] or feature
        genotype = row[3]
        phenotype = row[5]
        data_dict.setdefault(feature, {})
        data_dict[feature][genotype] = phenotype
    while again == "y":
        print("AVAILABLE FEATURES:")
        for f in data_dict:
            print(f)
        feature_choice = input("Please select a feature: ").strip()
        if feature_choice in data_dict:
                print("POSSIBLE GENOTYPES:")
                for g in data_dict[feature_choice]:
                    print(g)
                genotype = input("Please input the genotype: ").strip()
                if genotype in data_dict[feature_choice]:
                        print(f"This corresponds to the physical attribute:", data_dict[feature_choice][genotype])
                else:
                        print("Invalid genotype.")
        else:
                    print("Invalid feature.")
        again = input("Would you like to run again (y or n)? ")
        
if __name__ == "__main__":
    main()
