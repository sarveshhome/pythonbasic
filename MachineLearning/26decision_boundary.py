import time
import matplotlib.pyplot as plt
import numpy as np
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


slope = 0.1
X = np.arange(0, 8)


fig, ax = plt.subplots()
ax.scatter(oranges_x,
    oranges_y,
    c="orange",
    label="oranges")
ax.scatter(lemons_x,
        lemons_y,
        c="y",
        label="lemons")
slope = 0.45 / 0.5
ax.plot(X, slope * X, linewidth=2)

ax.grid()
plt.show()

print(slope)