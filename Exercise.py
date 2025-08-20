# Here’s what you’ll need your code to do:
# accept a starting value, xo, and the function, f(.), to optimize
# implement the iterative algorithm
# implement the stopping criterion (feel free to keep this simple)
# calculate the first and second derivatives using a basic finite difference approach to estimating the derivative based on the definition of a derivative as a limit
# note that the second derivative can be seen as calling the first derivative twice…
# consider what to return as the output (feel free to keep it simple)
# don’t worry much for now about making your code robust or dealing with tricky situations

import math
import numpy as np
import matplotlib.pyplot as plt
from scipy.misc import derivative
import sympy as sp

X_0 = 0
f = x**3 + x**2 + 1

def Newton_method(t):
    if t <= 1:
        return X_0
    for i in range(2,t+1): 
        return Newton_method(t-1) - derivative(f, t-1)/derivative(f, t-1, n=2)
    