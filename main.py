import numpy as np
from module.SetMatrix import Amatrix
from module.SetMatrix import no_matrix
from module.SetMatrix import setshape
from module.SetMatrix import SetBMatrix
from module.MatrixOperation import See_Determinant
from module.MatrixOperation import See_MatrixRank
from module.MatrixOperation import See_MatrixInverse
from module.MatrixOperation import See_Comatrix
from module.MatrixOperation import ScalarOperation


def main_menu():
    print("\n[===[==[=[=[-[_[Matrix Calculator]_]-]=]=]==]===]\n")
    print("1} Create matrix / Change matrix")
    print("2} See matrix")
    print("3} See matrix determinant")
    print("4} See matrix rank")
    print("5} See matrix inverse")
    print("6} See Comatrix")
    print("7} Do operations with scalars")
    print("8} Make a matrix product with another matrix")
    print("9} Exit")



have_matrix = False  #This variable will be useful for the program to determine if the main matrice is created.

A_matrix_shape = 0   #this one is useful for the function thats create the main matrice.



#the main loop that will make the program interactive via the terminal
while True:
    matrix_Determinant = 0
    matrix_Rank = 0

    #"action" is the user's input 
    action = 0
    
    main_menu()

        #input validation and cleaning (error prevention)
    while True:
        while True:
            try :
                action = int(input("\n"))
                break
            except ValueError:
                print("enter a valid option")
        if action > 0 and action <=9:
            break
        else:
            continue

    #this input will create a matrix or change the current one
    if action == 1:
        A_matrix_shape = setshape()
        line = A_matrix_shape[0]
        columns = A_matrix_shape[1]
        A_Matrix = Amatrix(line,columns)
        have_matrix = True
        continue

    #this input will show the current matrix:
    elif action == 2:
        if have_matrix == True:
            print(A_Matrix)
        else:
            action = no_matrix()

    #this input will calculate and show the matrix DETERMINANT:
    elif action == 3:
        if have_matrix == True:
            See_Determinant(A_Matrix,matrix_Determinant)
        elif have_matrix == False:
            action = no_matrix()

    #this input will calculate and show the matrix RANK:
    elif action == 4:
        if have_matrix == True:
            See_MatrixRank(A_Matrix,matrix_Rank)
        else:
            action = no_matrix()

    #this input will show the matrix INVERSE:
    elif action == 5:
        if have_matrix == True:
            See_MatrixInverse(A_Matrix)
        else:
            action = no_matrix()

    #this input will calculate the COMATRIX of the current matrix then it will show it:
    elif action == 6:
        if have_matrix == True:
            See_Comatrix(A_Matrix)
        else:
            action = no_matrix()

    #this input will perform a calculation using the selected matrix and a value:
    elif action == 7:
        if have_matrix == True:
            ScalarOperation(A_Matrix)
        else:
            action = no_matrix()

    #this input will create a second matrix and calculate a matrix product using the current matrix and the second one:
    elif action == 8:
        if have_matrix == True:
            SetBMatrix(A_Matrix)
        else: 
            action = no_matrix()

    #it’s the same option as the first entry,i placed a second one here because in the previous input option if there isnt a current matrix created it will return "action" as 1 so it will create matrix
    if action == 1:
            A_matrix_shape = setshape()
            line = A_matrix_shape[0]
            columns = A_matrix_shape[1]
            A_Matrix = Amatrix(line,columns)
            have_matrix = True
            continue
    
    #it will just end the program
    if action == 9:
        break
    