import pandas as pd
import numpy as np

# Load data
df= pd.read_csv('patient_data.csv')

# Convert date columns
df['Admission Date'] = pd.to_datetime(df['Admission Date'])
df['Discharge Date'] = pd.to_datetime(df['Discharge Date'])

# Calculate stay duration
df['Stay Duration'] = df['Discharge Date'] - df['Admission Date']

# Handle missing values
df.fillna({
    'Name':'Unknown',
    'Age': df['Age'].mean(),
    'Gender': df['Gender'].mode()[0]
}, inplace=True)

# Drop invalid values
df.dropna(subset=['Disease'],inplace=True)
