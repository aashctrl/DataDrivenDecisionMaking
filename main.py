#Explore the dataset
import pandas as pd
df = pd.read_csv("MedicalCostPersonalDataset.csv")
print(df.head())
print(df.info())
print(df.isnull().sum())
print(df.describe())
#Perform t-test
from scipy import stats
smokers = df[df["smoker"] == "yes"]["charges"]
non_smokers = df[df["smoker"] == "no"]["charges"]
t_value, p_value = stats.ttest_ind(smokers, non_smokers)
print("\nT-TEST RESULTS")
print("t-value:", t_value)
print("p-value:", p_value)
#Perform chi-square test
from scipy.stats import chi2_contingency
import pandas as pd
table = pd.crosstab(df["sex"], df["smoker"])
chi2, p, dof, expected = chi2_contingency(table)
print("\nCHI-SQUARE RESULTS")
print("chi-square:", chi2)
print("p-value:", p)
print("Expected values:\n", expected)
#Correlation analysis
r = df["bmi"].corr(df["charges"])
print("\nCORRELATION RESULTS")
print("Correlation coefficient:", r)
#Scatter plot
import matplotlib.pyplot as plt
plt.figure(figsize=(8, 6))
plt.scatter(df["bmi"], df["charges"])
plt.xlabel("BMI")
plt.ylabel("Charges")
plt.title("BMI vs Medical Charges")
plt.tight_layout()
plt.show()