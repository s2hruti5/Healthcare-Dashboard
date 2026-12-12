import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
# Bar chart for disease-wise count

data= pd.read_csv('patient_data.csv')


disease_count = data['Disease'].value_counts().reset_index()
disease_count.columns = ['Disease', 'Count']

sns.barplot(x='Disease', y='Count', data=disease_count)
plt.show()

plt.figure(figsize=(10, 6))
sns.barplot(x='Disease', y='Count', data=disease_count)

plt.title('Disease-wise Patient Count')
plt.show()
