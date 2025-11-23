from fitting_functions import *
import numpy as np
import matplotlib.pyplot as plt
import scipy
from scipy.stats import norm
data = np.genfromtxt("tips.csv", delimiter=",", skip_header=1, usecols=(0,1,6))

bill = data[:, 0]
tip  = data[:, 1]
pct  = data[:, 2]

params, params_cov = scipy.optimize.curve_fit(linear, bill, tip)
m = round(params[0],2)
b = round(params[1],2)

print_equation(m, b, "Dollars" , "Dollars")
#y =0.18Dollar/Dollars+-0.29Dollars
plt.figure()
plt.scatter(bill, pct)
plt.plot(bill, linear(bill, m, b))
plt.xlabel("Bill (dollars)")
plt.ylabel("PctTip (%)")
plt.title("Tip vs Bill")
plt.show()

params2, params2_cov = scipy.optimize.curve_fit(linear, bill, pct)
m2 = round(params2[0],2)
b2 = round(params2[1],2)

print_equation(m2, b2, "%", "dollars")
#y =0.05%/dollars+15.51%
plt.figure()
plt.scatter(bill, pct)
plt.plot(bill, linear(bill, m2, b2))
plt.xlabel("Bill (dollars)")
plt.ylabel("PctTip (%)")
plt.title("Percent Tip vs Bill")
plt.show()
