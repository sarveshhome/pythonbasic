import os
import importlib.util
import numpy as np
spec = importlib.util.spec_from_file_location("leamon_side", os.path.join(os.path.dirname(__file__), "24A_SIMPLE_NEURAL_NETWORK.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

oranges_x = mod.oranges_x
oranges_y = mod.oranges_y
lemons_x = mod.lemons_x
lemons_y = mod.lemons_y


from collections import Counter
evaluation = Counter()
for point in zip(oranges_x, oranges_y):
    res = p(point)
    if res < 0:
        evaluation['corrects'] += 1
    else:
        evaluation['wrongs'] += 1


for point in zip(lemons_x, lemons_y):
    res = p(point)
    if res >= 0:
     evaluation['corrects'] += 1
    else:
     evaluation['wrongs'] += 1
    
print(evaluation)


### Summary
# In this code, we are evaluating the performance of a neural network model on two datasets: oranges and lemons. 
# The model's predictions are compared against the actual labels, and the results are counted