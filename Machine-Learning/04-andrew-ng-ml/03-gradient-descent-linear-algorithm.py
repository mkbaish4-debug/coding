import numpy as np
import matplotlib.pyplot as plt
import math


x_train = np.array([1.0, 2.0])
y_train = np.array([300.0, 500.0])    
    
def compute_cost(x, y, w, b):
    m = x.shape[0]
    cost_sum = 0
    for i in range(m):
        f_wb = x[i]*w + b
        cost = f_wb - y[i]
        cost_squared = cost**2
        cost_sum = cost_sum + cost_squared  
        
    total_cost = (1/(2*m))*(cost_sum)
    return total_cost

def compute_gradient(x, y, w, b):
    m = x.shape[0]
    dj_dw = 0
    dj_db = 0
    for i in range(m):
        f_wb = x[i]*w + b
        dj_dw_i = (f_wb - y[i])*x[i]
        dj_db_i = (f_wb - y[i])
        dj_dw += dj_dw_i
        dj_db += dj_db_i
        
    dj_dw = dj_dw/m
    dj_db = dj_db/m
    
    return dj_dw, dj_db

def gradient_descent(x, y, w_in, b_in, alpha, num_iters, cost_function, gradient_function):
    
    J_history = []
    p_history = []
    
    w = w_in
    b = b_in
    
    for i in range(num_iters):
        dj_dw, dj_db = gradient_function(x, y, w, b)

        w = w - alpha*dj_dw
        b = b - alpha*dj_db
        
        if i < 100000:
            J_history.append(cost_function(x, y , w, b))
            p_history.append([w, b])
            
        if i%math.ceil(num_iters/10) == 0:
            print(f"\nIteration {i:4}: Cost {J_history[-1]:.2e}",
                  f"dj_dw: {dj_dw:.2e}, dj_bd: {dj_db:.2e}", 
                  f"w: {w:.2e}, b: {b:.2e}")
            
        
    return w, b, J_history, p_history

w_in = 0
b_in = 0
tmp_alpha = 1.0e-2
iterations = 10000

w_final, b_final, J_hist, p_hist = gradient_descent(x_train, y_train, w_in, b_in, tmp_alpha, 
                                                    iterations, compute_cost, compute_gradient)

print(f"\n(w, b) found by gradient decsent: ({w_final:8.4f}, {b_final:8.4f})")
        
fig, ax = plt.subplots(1, 2, constrained_layout = True, figsize = (12, 4))

ax[0].plot(J_hist[:100])
ax[1].plot(1000 + np.arange(len(J_hist[1000:])), J_hist[1000:])   

ax[0].set_title("Cost vs. iteration(start)");  ax[1].set_title("Cost vs. iteration (end)")
ax[0].set_ylabel('Cost')            ;  ax[1].set_ylabel('Cost') 
ax[0].set_xlabel('iteration step')  ;  ax[1].set_xlabel('iteration step') 

plt.show()   
    
print(f"\n1000 sqft house prediction {w_final*1.0 + b_final:0.1f} Thousand dollars")
print(f"1200 sqft house prediction {w_final*1.2 + b_final:0.1f} Thousand dollars")
print(f"2000 sqft house prediction {w_final*2.0 + b_final:0.1f} Thousand dollars")





