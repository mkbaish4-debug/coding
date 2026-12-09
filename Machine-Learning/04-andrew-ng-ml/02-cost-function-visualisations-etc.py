import numpy as np
import matplotlib.pyplot as plt
import random

x = np.array([1.0, 1.7, 2.0, 2.5, 3.0, 3.2])
y = np.array([250, 300, 480,  430,   630, 730,])

m = np.shape(x)[0]

f_wb = np.zeros(m)

def compute_cost(f_wb, x, y, w, b):
    cost_sum = 0
    for i in range(m):
        f_wb[i] = x[i]*w + b
        cost = (f_wb[i] - y[i])**2
        cost_sum += cost
        
    total_cost = (1/(2*m))*cost_sum
    
    return total_cost



                
        

