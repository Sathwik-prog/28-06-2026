# import libraries
import pandas as pd
import statistics as stats
import seaborn as sns
import numpy as np

# import dataset
data = sns.load_dataset('iris')

# find mean of feature sepal length
mode_sepal_length = stats.mode(np.array(data['sepal_length']))
print("Mode Sepal Length: ", mode_sepal_length)