# credit_card_fraud_detection
AI-Based Credit Card Fraud Detection and Automated Alert System

📌 Project Overview

The AI-Based Credit Card Fraud Detection and Automated Alert System is a machine learning project designed to identify potentially fraudulent credit card transactions.

The system analyzes transaction data using machine learning algorithms and predicts whether a transaction is legitimate or fraudulent. It also provides a dashboard to monitor transactions and display fraud detection results.

🎯 Objectives

- Detect fraudulent credit card transactions using Machine Learning.
- Improve fraud detection through data preprocessing and model training.
- Handle imbalanced datasets using SMOTE.
- Compare the performance of different machine learning algorithms.
- Provide a dashboard for monitoring fraud detection results.
- Generate alerts for suspicious transactions.

🛠️ Technologies Used

- Programming Language: Python
- Frontend: Streamlit
- Database: MySQL
- Machine Learning: Scikit-learn
- Data Processing: Pandas, NumPy
- Data Visualization: Matplotlib
- Imbalanced Data Handling: SMOTE
- Model Explainability: SHAP

 Machine Learning Algorithms

The project explores the following algorithms:

1. Logistic Regression
2. Random Forest
3. XGBoost

These algorithms are used to classify transactions as legitimate or fraudulent and compare model performance.

 Key Features

- User Login and Authentication
- Admin Dashboard
- Credit Card Transaction Analysis
- Data Preprocessing
- Fraud Detection using Machine Learning
- Model Performance Comparison
- Fraud Detection History
- Transaction Visualization
- Automated Fraud Alert Module

📂 Project Structure

credit_card_fraud_detection/
│
├── app.py
│
├── modules/
│   ├── __init__.py
│   ├── preprocessing.py
│   ├── model.py
│   ├── detection.py
│   ├── history.py
│   └── sms_alert.py
│
├── requirements.txt
│
└── README.md

⚙️ Installation and Setup

Step 1: Clone the Repository

git clone https://github.com/ArchanaMedepalli/credit_card_fraud_detection.git

Step 2: Navigate to the Project Folder

cd credit_card_fraud_detection

Step 3: Create a Virtual Environment

python -m venv venv

Step 4: Activate the Virtual Environment

Windows:

venv\Scripts\activate

Step 5: Install Required Libraries

pip install -r requirements.txt

Step 6: Run the Application

streamlit run app.py

📊 Dataset

The project uses a credit card transaction dataset for training and evaluating machine learning models.

The dataset contains transaction-related features used to identify fraudulent activities.

Note: The dataset is not included in this repository because of its large file size. Place the dataset in the required project location before running the application.

 Future Enhancements

- Improve fraud detection accuracy.
- Integrate real-time transaction monitoring.
- Enhance automated email and SMS notifications.
- Improve dashboard visualization.
- Deploy the application on a cloud platform.

Developed By

Archana Medepalli

B.Tech – Computer Science and Engineering

St. Martin's Engineering College

📌 Project Domain

Artificial Intelligence | Machine Learning | Financial Fraud Detection

⭐ If you find this project interesting, feel free to explore the repository!
