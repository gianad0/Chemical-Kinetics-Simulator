# test out differential equations
'''
x, y = symbols('x y')
sum = x + exp(x)
f = log(x) # natural logarithm

eq1 = Eq(cos(x), y)
eq2 = Eq(sin(x), y)

def solutions(max):
    i = 0
    while i < max:
        yield nsolve((eq1, eq2), (x,y), (-10, 10))[i] # nsolve -> solves systems of equations
        i += 1

for n in solutions(2):
    print(n)
'''

from sympy import *
from Reactions import Reaction 
import matplotlib.pyplot as mpl
import numpy as np

def inputFloat(message):
    while True:
        num = input(message)
        try:
            if float(num) >= 0:
                return float(num)
            else:
                print("Please enter a float greater than 0")
        except:
            print("Please enter a float")
            continue

def inputInt(message):
    while True:
        num = input(message)
        try:
            if int(num) > 0:
                return int(num)
            else:
                print("Please enter an integer greater than or equal to 1")
        except:
            print("Please enter an integer")
            continue

def inputFloatLowerBound(message, bound):
    while True:
        num = inputFloat(message)
        if num > bound:
            return num
        else:
            print(f"Please enter an integer greater than {bound}")

def inputIntLowerBound(message, bound):
    while True:
        num = inputInt(message)
        if num > bound:
            return num
        else:
            print(f"Please enter an integer greater than {bound}")

def formatted(time, rConcen, pConcen):
    return f"{time:^15}{rConcen:^12}{pConcen:^12}"

def simulateReaction(A, B, a, b, t, k):
    if a == 1:
        x = A*(1 - exp(-1*k*t)) / a
    else:
        x = (A - (A**(1-a) + (k*(a-1)*t))**(1 / (1-a))) / a

    reactantConcentration = A - a * x
    productConcentration = B + b * x

    return reactantConcentration, productConcentration

#def 

# make a function to enter formula and coeff on same line
def myReaction():
    return Reaction(input("Reactant Formula: "), 
                    inputInt(f"Coefficient of Reactant: "), 
                    input("Product Formula: "), 
                    inputInt(f"Coefficient of Product: "),
                    inputFloatLowerBound("Rate Constant, k: ", 0),
                    inputFloatLowerBound("Reactant Concentration: ", 0),
                    inputFloatLowerBound("Product Concentration: ", 0))

reaction = myReaction()
A, B, a, b, k = reaction.reactantInitial, reaction.productInitial, reaction.rCoeff, reaction.pCoeff, reaction.rateConstant

finalTime = inputIntLowerBound("Measure Concentration Until: ", 0)
timeInterval = inputIntLowerBound("Time Interval: ", 0)

changingRConcen = []
changingPConcen = []
times = [t for t in range(0, finalTime + timeInterval, timeInterval)]

print(formatted("Time", str(reaction.reactant) + " (M)", str(reaction.product) + " (M)"))
for t in times:
    reactantConcentration, productConcentration = simulateReaction(A, B, a, b, t, k)
    print(formatted(f"{t:.1f}", f"{reactantConcentration:.2f}", f"{productConcentration:.2f}"))

    changingRConcen.append(reactantConcentration)
    changingPConcen.append(productConcentration)

times = np.array(times)
reactantsGraph = np.array(changingRConcen)
productsGraph = np.array(changingPConcen)

mpl.plot(times, reactantsGraph, color='r', label=f"[{reaction.reactant}]")
mpl.plot(times, productsGraph, color='g', label=f"[{reaction.product}]")

mpl.title(f"Concentrations of [{reaction.reactant}] and [{reaction.product}] vs Time")
mpl.xlabel("Time (s)")
mpl.ylabel("Concentration (M)")

mpl.legend()
mpl.show()