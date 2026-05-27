import pandas as pd
import matplotlib.pyplot as plt

# Create dataset
data = {
    'Student':['A','B','C','D','E'],
    'StudyHours':[2,4,6,8,10],
    'Attendance':[60,70,80,90,95],
    'Marks':[40,50,65,80,90]
}

# Convert to dataframe
df = pd.DataFrame(data)

# Display dataset
print("Dataset Output")
print(df)

# Statistical summary
print("\nStatistical Summary")
print(df.describe())

# Correlation
print("\nCorrelation Output")
print(df.corr(numeric_only=True))

# Graph
plt.plot(df['StudyHours'], df['Marks'], marker='o')
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")
plt.show()