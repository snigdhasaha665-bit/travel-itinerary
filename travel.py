import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.DataFrame({
    'month': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
    'temperature (C)':[10, 12, 15, 18, 22, 25, 28, 27, 24, 20, 15, 12]
})

print(data.head())
print(data.info())

print(data.isnull().sum())

temp = data['temperature (C)']

print("Mean temperature:", np.mean(temp))
print("variance", np.var(temp))
print("standard deviation", np.std(temp))

for i in range(1, 13):
    month = data[data['month']==i]['temperature (C)']

    print("\nMonth:", i)
    print("Mean temperature:", np.mean(month))
    print("standard deviation:", np.std(month))