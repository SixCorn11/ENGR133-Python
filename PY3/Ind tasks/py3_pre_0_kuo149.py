"""
Course Number: ENGR 13300
Semester: e.g. Fall 2026

Description:
    Creating UDFs that create a matrix and can print its row and columns.

Assignment Information:
    Assignment:     e.g. 7.2.1 Py1 Team 1 (for Python 1 Team task 1)
    Team ID:        SC1-01
    Author:         Nathaniel Kuo, kuo149@purdue.edu
    Date:           09/21/2026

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

def build_matrix(rows, cols):
    matrix = []
    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(i * cols + j + 1)
        matrix.append(row)
    return matrix

def traverse_with_for(x):
    for i in range(len(x)):
        for j in range(len(x[i])):
            print(f"X[{i},{j}] = {x[i][j]}")
def traverse_with_while(x, stop):
    i = 0
    while i < len(x):
        j = 0
        while j < len(x[i]):
            if x[i][j] == stop:
                return
            print(f"X[{i},{j}] = {x[i][j]}")
            j += 1
        i += 1
        
def main():
    print("Enter Matrix Dimensions")
    rows = int(input("Enter rows: "))
    cols = int(input("Enter columns: "))
    print ("FOR loop traversal:")
    traverse_with_for(build_matrix(rows, cols))
    print("Enter Matrix Dimensions")
    rows = int(input("Enter rows: "))
    cols = int(input("Enter columns: "))
    stop = int(input("Enter Stop Value: "))
    print ("WHILE loop traversal:")
    traverse_with_while(build_matrix(rows, cols), stop)
if __name__ == "__main__":
    main()
