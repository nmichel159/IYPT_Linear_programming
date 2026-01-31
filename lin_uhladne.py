from pulp import LpMaximize, LpProblem, LpStatus, lpSum, LpVariable
from itertools import product
import math
import time

def prevodLPdolosovania(pocetKOL,pocetMIESTNOSTI, model):
    losovanie=[]

    
    for s in range(pocetKOL):
        
        zoznamicek=[[]]*pocetMIESTNOSTI
        losovanie+=[zoznamicek.copy()]

    for var in model.variables():
        if (var.name!="__dummy"):
            zoznamik=var.name.split(",")
            
            zoznamik2=zoznamik[0].split("(")

            zoznamik3=zoznamik[1].split("_")
            zoznamik4=zoznamik[2].split("_")
            zoznamik5=zoznamik4[1].split(")")
        
            zoznam=[int(zoznamik2[1]),int(zoznamik3[1]),int(zoznamik5[0])]

            if (var.value()==1):
                losovanie[zoznam[1]-1][zoznam[2]-1]=losovanie[zoznam[1]-1][zoznam[2]-1]+[int(zoznam[0])]
    return losovanie

def calculate(matica_susednosti, zoznam_timov, pocet_kol, pocet_troj, pocet_stvor):
##    zoznam = list(range(1,13+1))
##    zoznam2 = list(range(1,5+1))
##    zoznam3 = list(range(1,4+1))
    zoznam =zoznam_timov
    zoznam2=list(range(1,pocet_kol+1))
    zoznam3=list(range(1,pocet_troj+pocet_stvor+1))

    # Create the model
    model = LpProblem(name="small-problem", sense=LpMaximize)

    #x = LpVariable.dicts('x', list(product(zoznam, zoznam2, zoznam3)) , cat = 'Binary')
    x = LpVariable.dicts('x', list(product(zoznam, zoznam2, zoznam3)) , lowBound = 0, upBound = 1, cat = 'Integer')
    #x = LpVariable.dicts('x', list(product(zoznam, zoznam2, zoznam3)) , lowBound = 0, upBound = 1)

    ro = list(product(zoznam,zoznam, zoznam2, zoznam3))

    ro_new = []

    for i in range(len(ro)):
        if ro[i][0] < ro[i][1]:#zmenit na !=
            ro_new.append(ro[i])

    ##ro = LpVariable.dicts('ro', ro_new , cat = 'Binary')       
    #ro = LpVariable.dicts('ro', ro_new , lowBound = 0, upBound = 1, cat = 'Integer')

    #ro = LpVariable.dicts('ro', ro_new , lowBound = 0, upBound = 1)

    I = len(zoznam)
    J = len(zoznam2)
    K = len(zoznam3)

    for i in zoznam:
        for j in range(J):

            model += lpSum(x[(i,j+1,k)] for k in zoznam3) == 1


    for j in range(J):
        for k in range(K):
            if k<(pocet_troj):
            #if k <= 3: # zmenit cislo 2 na parameter
                model += lpSum(x[(i,j+1,k+1)] for i in zoznam) == 3
            else:
                model += lpSum(x[(i,j+1,k+1)] for i in zoznam) == 4

    ##for i1 in range(I):
    ##    for i2 in range(I):
    ##        for j in range(J):
    ##            for k in range(K):
    ##                if i1 != i2:
    ##                    model += (x[(i1+1,j+1,k+1)] + x[(i2+1,j+1,k+1)]) - 1 <= ro[i1+1,i2+1,j+1,k+1]
    ##
    ##for i1 in range(I):
    ##    for i2 in range(I):
    ##        if i1 != i2:
    ##            model += lpSum(ro[i1+1,i2+1,j,k] for (j,k) in list(product(zoznam2,zoznam3))) <= 1


    for i1 in zoznam:
        for i2 in zoznam:
            for j1 in range(J):
                for j2 in range(J):
                    for k1 in range(K):
                        for k2 in range(K):
                            if i1 < i2 and j1<j2 :
                                model += x[(i1,j1+1,k1+1)] + x[(i2,j1+1,k1+1)] +x[(i1,j2+1,k2+1)] + x[(i2,j2+1,k2+1)] <= 3

   
    for i1 in zoznam:
        for i2 in zoznam:
            if i1<i2:
                if (matica_susednosti[i1][i2]==0):
                    for j1 in range(J):
                        for k1 in range(K):
                            model+=x[(i1,j1+1,k1+1)] + x[(i2,j1+1,k1+1)]  <= 1
                                        
                                    
                    
    
    ##model += lpSum([0])

    # Solve the problem
    status = model.solve()
    
    if (status==0):
        return status
    else:
        return prevodLPdolosovania(pocet_kol,pocet_troj+pocet_stvor, model)

    #return model







##matica=[[0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1], [1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0], [1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0], [1, 1, 1, 0, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1], [1, 1, 1, 0, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 0, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1], [1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1], [1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0], [1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1], [1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1], [0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1], [0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1], [1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0]]
##calculate(matica, [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19], 3, 4, 2)

'''

def calculate(matica_susednosti, zoznam_timov, pocet_kol, pocet_troj, pocet_stvor):
    
    zoznam = list(range(1,len(zoznam_timov)+1))
    zoznam2 = list(range(1, pocet_kol+1))
    zoznam3 = list(range(1, pocet_troj+pocet_stvor+1))

    # Create the model
    model = LpProblem(name="small-problem", sense=LpMaximize)
    
    #tmp = LpVariable.dicts(name='premenne', lowBounde = 0, upBound = 1, [(i,j,k) for i in zoznam,
                                                    # for j in zoznam2,
                                                     #for k in zoznam3])
    
    

    
    # Initialize the decision variables
    x = LpVariable(name="x", lowBound=0)
    #x = LpVariable(name="x", lowBound=0.5, upBound = 2, cat = 'Integer')
    
    y = LpVariable(name="y", lowBound=0)
    
    # Add the constraints to the model
    model += (2 * x + y <= 20)
    model += (4 * x - 5 * y >= -10)
    model += (-x + 2 * y >= -2)
    model += (-x + 5 * y == 15)
    
    # Add the objective function to the model
    model += lpSum([x, 2 * y])
    
    # Solve the problem
    status = model.solve()
    
    print(f"status: {model.status}, {LpStatus[model.status]}")
    print(f"objective: {model.objective.value()}")
    
    for var in model.variables():
         print(f"{var.name}: {var.value()}")
         
    for name, constraint in model.constraints.items():
        print(f"{name}: {constraint.value()}")
    
    return model
    
    

# # Create the model
# model = LpProblem(name="small-problem", sense=LpMaximize)

# # Initialize the decision variables
# x = LpVariable(name="x", lowBound=0)
# #x = LpVariable(name="x", lowBound=0.5, upBound = 2, cat = 'Integer')

# y = LpVariable(name="y", lowBound=0)

# # Add the constraints to the model
# model += (2 * x + y <= 20)
# model += (4 * x - 5 * y >= -10)
# model += (-x + 2 * y >= -2)
# model += (-x + 5 * y == 15)

# # Add the objective function to the model
# model += lpSum([x, 2 * y])

# # Solve the problem
# status = model.solve()

# print(f"status: {model.status}, {LpStatus[model.status]}")
# print(f"objective: {model.objective.value()}")

# for var in model.variables():
#      print(f"{var.name}: {var.value()}")
     
# for name, constraint in model.constraints.items():
#     print(f"{name}: {constraint.value()}")
'''
