import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

data= pd.read_csv('patient_data.csv')

plt.figure(figsize=(10, 6))
sns.histplot(data['Age'], bins=10)
plt.title('Age Distribution')
plt.show()