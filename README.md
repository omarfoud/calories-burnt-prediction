# 🔥 Calories Burnt Prediction with XGBoost

This project applies **XGBoost Regression** to predict the number of calories burnt during exercise based on attributes like gender, age, height, weight, heart rate, and duration.

---

## 📂 Project Structure

├── calories_burnt.py # Main script (EDA, training, evaluation)
├── merged_csv.csv # Dataset (combined calories + exercise data)
├── requirements.txt # Dependencies
└── README.md # Project documentation
---

## ⚙️ Requirements

Install dependencies using:

```bash

pip install -r requirements.txt

🚀 How to Run

Clone the repository:

git clone https://github.com/omarfoud/calories-burnt-prediction.git

cd calories-burnt-prediction

Run the script:

python calories_burnt.py

Outputs:

Console prints:

Mean Absolute Error (MAE)

Visualization windows:

Gender distribution plot

Age, Height, and Weight distributions

Correlation heatmap

🔬 Approach

Dataset:

Combined calories + exercise dataset (merged_csv.csv)

Features: Gender, Age, Height, Weight, Duration, Heart_Rate, Body_Temp

Target: Calories

Preprocessing:

Converted Gender column to binary (male=0, female=1)

Exploratory Data Analysis (EDA):

Distribution plots of key features

Correlation heatmap of features vs target

Model:

XGBoost Regressor (default hyperparameters)

Evaluation:

Mean Absolute Error (MAE) on test data

📊 Example Output

Mean Absolute Error: 1.59

(Score may vary depending on train-test split.)

📌 Dataset

The dataset (merged_csv.csv) contains personal and exercise attributes along with calories burnt.

User_ID, Gender, Age, Height, Weight, Duration, Heart_Rate, Body_Temp, Calories

🤝 Contribution

Contributions are welcome! Open an issue or submit a pull request to improve the project.