# import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import statistics as stats

# import dataset
data = pd.read_csv('Titanic Dataset.csv')
data.head(5)

# check the datatype
data.dtypes

# check null values
data.isnull().sum()

"""###**Mean Value of age and fare **"""

# mean value of age
mean_age = np.mean(data['Age'])
print("Mean value of Age:", mean_age)

# mean value of fare
mean_fare = np.mean(data['Fare'])
print("Mean value of Fare:", mean_fare)

"""###**Median Value of age and fare **"""

median_age = np.median(data['Age'])
print("Median value of Age:", median_age)

median_fare = np.median(data['Fare'])
print("Median value of Fare:", median_fare)

"""###**Mode Value of age and fare **"""

median_age = np.median(data['Age'])
print("Median value of Age:", median_age)

median_fare = np.median(data['Fare'])
print("Median value of Fare:", median_fare)

mode_age = stats.mode(data['Age'])
print("Mode value of Age:", mode_age)

mode_class = stats.mode(data['Pclass'])
print("Mode value of Pclass:", mode_class)

"""###** Mode value for categorical feature - gender**"""

mode_gender = data['Gender'].value_counts().index[0]
print("Mode of feature Gender -", mode_gender)

