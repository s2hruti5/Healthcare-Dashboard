# import pandas as pd
# import numpy as np
# from Data_Cleaning

# # Group data by disease
# disease_count = df.groupby('Disease').size().reset_index(name='Count')

# # Calculate average stay time
# avg_stay_time = df.groupby('Disease')['Stay Duration'].mean().reset_index()

# # Analyze gender distribution
# gender_dist = df['Gender'].value_counts()

# # Analyze age groups
# age_groups = pd.cut(df['Age'], bins=[0, 18, 65, np.inf], labels=['Child', 'Adult', 'Senior'])
# age_dist = age_groups.value_counts()

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv('patient_data.csv')

# Group data by disease
disease_count = df.groupby('Disease').size().reset_index(name='Count')

# Calculate average stay time
avg_stay_time = df.groupby('Disease')['Stay Duration'].mean().reset_index()

# Analyze gender distribution
gender_dist = df['Gender'].value_counts()

# Analyze age groups
age_groups = pd.cut(df['Age'], bins=[0, 18, 65, np.inf], labels=['Child', 'Adult', 'Senior'])
age_dist = age_groups.value_counts()

# Create charts
plt.figure(figsize=(10, 6))
plt.bar(disease_count['Disease'], disease_count['Count'])
plt.title('Disease-wise Patient Count')
plt.show()

plt.figure(figsize=(6, 6))
plt.pie(gender_dist, labels=gender_dist.index, autopct='%1.1f%%')
plt.title('Gender Ratio')
plt.show()

plt.figure(figsize=(10, 6))
plt.hist(df['Age'], bins=10)
plt.title('Age Distribution')
plt.show()
