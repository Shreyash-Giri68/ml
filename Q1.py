#import library 
import pandas as pd
import matplotlib.pyplot as plt

#step 2 load the data

# Create dataset 1 (Student Info)
data1 = {
    'ID': [1, 2, 3, 4, 5],
    'Name': ['A', 'B', 'C', 'D', 'E'],
    'Age': [20, 21, None, 23, 24]   # Note: missing value
}

df1 = pd.DataFrame(data1)

# Create dataset 2 (Marks)
data2 = {
    'ID': [1, 2, 3, 4, 5],
    'Marks': [80, 90, 85, 200, 95]  # 200 is outlier
}

df2 = pd.DataFrame(data2)

#dispALY THE STRUCTIURE 

print(df1.info())       # Shows data types and null values
print(df1.describe())  # Summary statistics\


#merge the data set
# Merge using common column 'ID'

df = pd.merge(df1, df2, on='ID', how='inner')

print(df)


# Boxplot of Marks
plt.boxplot(df['Marks'])
plt.title("Boxplot of Marks")
plt.show()

Q1 = df['Marks'].quantile(0.25)
Q3 = df['Marks'].quantile(0.75)
IQR = Q3 - Q1

print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)

# Check missing values
print(df.isnull().sum())

# Fill missing values (Age column)
df['Age'].fillna(df['Age'].mean(), inplace=True)



# Define limits
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

# Remove outliers
df_clean = df[(df['Marks'] >= lower) & (df['Marks'] <= upper)]

print(df_clean)


# Boxplot after removing outliers
plt.boxplot(df_clean['Marks'])
plt.title("Cleaned Data Boxplot")
plt.show()
