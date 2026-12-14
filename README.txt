CREDIT CARD FRAUD DETECTION - PHOTO BASED UI

This project is a Streamlit Python application.

SCREENS
-------
1. Dashboard
2. Upload Dataset
3. Dataset Preview
4. Preprocessing + SMOTE
5. Model Training
6. Fraud Detection
7. Alert History
8. Reports

WORKFLOW
--------
CSV Upload
    ->
Dataset Display
    ->
Preprocessing
    ->
SMOTE
    ->
Random Forest
    ->
Fraud/Genuine Detection
    ->
Fraud: SMS Alert
Genuine: No SMS

DATASET
-------
The target column must be:
Class

0 = Genuine
1 = Fraud

TWILIO_AUTH_TOKEN
TWILIO_PHONE_NUMBER

NOTE
----
SMOTE is applied only to training data after train/test splitting.