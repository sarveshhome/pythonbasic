import os

import importlib.util
import numpy as np
spec = importlib.util.spec_from_file_location("leamon_side", os.path.join(os.path.dirname(__file__), "23leamon_side.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

oranges_x = mod.oranges_x
oranges_y = mod.oranges_y
lemons_x = mod.lemons_x
lemons_y = mod.lemons_y

from sklearn.model_selection import train_test_split
import random
oranges = list(zip(oranges_x, oranges_y))
lemons = list(zip(lemons_x, lemons_y))

# labelling oranges with 0 and lemons with 1:
labelled_data = list(zip(oranges + lemons,
    [0] * len(oranges) + [1] * len(lemons)))
random.shuffle(labelled_data)

data, labels = zip(*labelled_data)
res = train_test_split(data, labels,
                        train_size=0.8,
                        test_size=0.2,
                        random_state=42)

train_data, test_data, train_labels, test_labels = res

print(train_data[:10], train_labels[:10])


###0.9999999999999996
#[(np.float64(2.657005350775455), np.float64(6.044515893271952)), (np.float64(2.953765108241222), np.float64(6.238838459290918)), (np.float64(1.2918844366943794), np.float64(4.0381629387277025)), (np.float64(4.278566956288689), np.float64(0.8213955604377843)), (np.float64(5.682711157425879), np.float64(3.219253550218033)), (np.float64(4.938633566761928), np.float64(2.3793967443121713)), (np.float64(2.42498477051518), np.float64(4.995113527951154)), (np.float64(1.6196265164908288), np.float64(5.0662163832917875)), (np.float64(1.7905650962692437), np.float64(4.392511228732445)), (np.float64(5.104583715840486), np.float64(0.7904679583190013))] [1, 1, 1, 0, 0, 0, 1, 1, 1, 0]
