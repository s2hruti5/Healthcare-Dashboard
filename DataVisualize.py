# Data Visualization
# Here's an example code snippet for data visualization:

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


data= pd.read_csv('patient_data.csv')


# Pie chart for gender ratio
plt.figure(figsize=(6, 6))
gender_dist =data['Gender'].value_counts()
plt.pie(gender_dist, labels=gender_dist.index, autopct='%1.1f%%')
plt.show()
plt.pie(gender_dist, labels=gender_dist.index,autopct='%1.1f%%')
plt.title('Gender Ratio')
plt.show()

# # Bar chart for disease-wise count
# plt.figure(figsize=(10, 6))
# sns.barplot(x='Disease', y='Count', data=disease_count)
# plt.title('Disease-wise Patient Count')
# plt.show()

# # Histogram for age distribution
# plt.figure(figsize=(10, 6))
# sns.histplot(data['Age'], bins=10)
# plt.title('Age Distribution')
# plt.show()