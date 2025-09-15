import pandas as pd  
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from xgboost import XGBRegressor
from sklearn import metrics

# Load the dataset
df = pd.read_csv('merged_csv.csv')
# Print the first 5 rows of the dataset
#print(df.head())
#print(df.info())
#print(df.isnull().sum())

# Convert the 'Gender' column to binary values
df['Gender'].replace({'male': 0, 'female': 1}, inplace=True)

sns.countplot(x='Gender', data=df)
plt.show()

sns.distplot(df['Age'])
plt.show()

sns.distplot(df['Height'])
plt.show()

sns.distplot(df['Weight'])
plt.show()

corrlation=df.corr()
plt.figure(figsize=(10,10))
sns.heatmap(corrlation,cbar=True,fmt='.1f',square=True,annot_kws={'size':8}, annot=True,cmap='coolwarm')
plt.show()


# Split the dataset into features and target variable
X = df.drop(['User_ID', 'Calories'], axis=1)
y = df['Calories']

# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=2)

# Train the XGBoost model
model = XGBRegressor()
model.fit(X_train, y_train)

# Make predictions on the test set
y_pred = model.predict(X_test)

# Evaluate the model
print('Mean Absolute Error:', metrics.mean_absolute_error(y_test, y_pred))
#print('Mean Squared Error:', metrics.mean_squared_error(y_test, y_pred))
#print('Root Mean Squared Error:', np.sqrt(metrics.mean_squared_error(y_test, y_pred)))
#print('R2 Score:', metrics.r2_score(y_test, y_pred))


