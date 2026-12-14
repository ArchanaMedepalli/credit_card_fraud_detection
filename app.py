import streamlit as st
import pandas as pd

from modules.preprocessing import preprocess_data
from modules.model import train_model, get_metrics
from modules.detection import predict_transaction
from modules.sms_alert import send_fraud_sms
from modules.history import add_alert, get_history

st.set_page_config(
    page_title="Credit Card Fraud Detection",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- SESSION ----------------
for key, value in {
    "df": None,
    "preprocessed": False,
    "trained": False,
    "model": None,
    "scaler": None,
    "feature_columns": None,
    "metrics": None,
    "history": []
}.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ---------------- STYLE ----------------
st.markdown("""
<style>
    .stApp {
        background: #f4f7fb;
    }

    [data-testid="stSidebar"] {
        background: #102a43;
    }

    [data-testid="stSidebar"] * {
        color: white !important;
    }

    .brand {
        font-size: 25px;
        font-weight: 800;
        margin-bottom: 5px;
    }

    .subtitle {
        color: #d9e2ec;
        font-size: 13px;
        margin-bottom: 25px;
    }

    .hero {
        background: linear-gradient(135deg, #102a43, #243b53);
        padding: 45px;
        border-radius: 20px;
        color: white;
        margin-bottom: 25px;
    }

    .hero h1 {
        font-size: 42px;
        margin-bottom: 10px;
    }

    .hero p {
        font-size: 18px;
        color: #d9e2ec;
    }

    .card {
        background: white;
        border-radius: 16px;
        padding: 22px;
        box-shadow: 0 3px 15px rgba(16,42,67,.08);
        border: 1px solid #e6edf3;
        margin-bottom: 18px;
    }

    .card-title {
        font-size: 18px;
        font-weight: 700;
        color: #102a43;
    }

    .metric {
        background: white;
        border-radius: 14px;
        padding: 20px;
        border: 1px solid #e6edf3;
        box-shadow: 0 3px 12px rgba(16,42,67,.06);
    }

    .metric-label {
        color: #627d98;
        font-size: 14px;
    }

    .metric-value {
        color: #102a43;
        font-size: 28px;
        font-weight: 800;
    }

    .fraud-box {
        background: #fff1f2;
        border: 2px solid #e11d48;
        border-radius: 18px;
        padding: 25px;
        text-align: center;
    }

    .genuine-box {
        background: #ecfdf5;
        border: 2px solid #10b981;
        border-radius: 18px;
        padding: 25px;
        text-align: center;
    }

    .section-title {
        color: #102a43;
        font-size: 26px;
        font-weight: 800;
        margin: 10px 0 20px;
    }

    div.stButton > button {
        border-radius: 10px;
        font-weight: 700;
        min-height: 45px;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown('<div class="brand">🛡️ FraudGuard AI</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="subtitle">AI-powered credit card fraud detection</div>',
        unsafe_allow_html=True
    )

    page = st.radio(
        "MENU",
        [
            "Dashboard",
            "Upload Dataset",
            "Dataset Preview",
            "Preprocessing + SMOTE",
            "Model Training",
            "Fraud Detection",
            "Alert History",
            "Reports"
        ]
    )

    st.markdown("---")
    st.caption("AI & Machine Learning Project")


# ---------------- DASHBOARD ----------------
if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>Credit Card Fraud Detection</h1>
        <p>AI & Machine Learning based transaction monitoring system</p>
        <p>Detect suspicious transactions and generate instant fraud alerts.</p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)

    total = len(st.session_state.df) if st.session_state.df is not None else 0

    fraud = 0
    genuine = 0

    if st.session_state.df is not None and "Class" in st.session_state.df.columns:
        fraud = int((st.session_state.df["Class"] == 1).sum())
        genuine = int((st.session_state.df["Class"] == 0).sum())

    cards = [
        ("Total Transactions", f"{total:,}"),
        ("Fraud Cases", f"{fraud:,}"),
        ("Genuine Cases", f"{genuine:,}"),
        ("Alerts Generated", f"{len(st.session_state.history):,}")
    ]

    for col, (label, value) in zip([c1,c2,c3,c4], cards):
        with col:
            st.markdown(
                f"""
                <div class="metric">
                    <div class="metric-label">{label}</div>
                    <div class="metric-value">{value}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.markdown("### 🔐 System Workflow")

    flow = pd.DataFrame({
        "Step": [
            "1. Upload",
            "2. Preview",
            "3. Preprocess",
            "4. SMOTE",
            "5. Train Model",
            "6. Detect",
            "7. Alert"
        ],
        "Status": [
            "Ready" if st.session_state.df is not None else "Waiting",
            "Ready" if st.session_state.df is not None else "Waiting",
            "Completed" if st.session_state.preprocessed else "Waiting",
            "Completed" if st.session_state.preprocessed else "Waiting",
            "Completed" if st.session_state.trained else "Waiting",
            "Ready" if st.session_state.trained else "Waiting",
            "SMS on fraud"
        ]
    })

    st.dataframe(flow, use_container_width=True, hide_index=True)


# ---------------- UPLOAD ----------------
elif page == "Upload Dataset":

    st.markdown('<div class="section-title">📂 Upload Dataset</div>',
                unsafe_allow_html=True)

    st.markdown(
        '<div class="card"><div class="card-title">Credit Card Transaction Dataset</div>'
        '<p>Upload your CSV file to begin fraud detection.</p></div>',
        unsafe_allow_html=True
    )

    uploaded = st.file_uploader(
        "Choose CSV file",
        type=["csv"]
    )

    if uploaded:
        df = pd.read_csv(uploaded)
        st.session_state.df = df

        # Reset downstream states after a new upload
        st.session_state.preprocessed = False
        st.session_state.trained = False
        st.session_state.model = None

        st.success("✅ Dataset uploaded successfully!")

        a, b, c = st.columns(3)
        a.metric("Rows", f"{len(df):,}")
        b.metric("Columns", len(df.columns))
        c.metric("Missing Values", int(df.isnull().sum().sum()))

        st.markdown("### First 10 Records")
        st.dataframe(df.head(10), use_container_width=True)


# ---------------- PREVIEW ----------------
elif page == "Dataset Preview":

    st.markdown('<div class="section-title">📊 Dataset Preview</div>',
                unsafe_allow_html=True)

    if st.session_state.df is None:
        st.warning("Upload the dataset first.")
    else:
        df = st.session_state.df

        st.dataframe(
            df,
            use_container_width=True,
            height=500
        )

        if "Class" in df.columns:
            genuine = int((df["Class"] == 0).sum())
            fraud = int((df["Class"] == 1).sum())

            c1, c2 = st.columns(2)
            c1.metric("🟢 Genuine", f"{genuine:,}")
            c2.metric("🔴 Fraud", f"{fraud:,}")

            chart = pd.DataFrame({
                "Transactions": [genuine, fraud]
            }, index=["Genuine", "Fraud"])

            st.bar_chart(chart)


# ---------------- PREPROCESSING ----------------
elif page == "Preprocessing + SMOTE":

    st.markdown('<div class="section-title">⚙️ Preprocessing + SMOTE</div>',
                unsafe_allow_html=True)

    if st.session_state.df is None:
        st.warning("Upload a dataset first.")
    else:

        if st.button("▶ Start Preprocessing", use_container_width=True):

            with st.spinner("Processing dataset..."):
                result = preprocess_data(st.session_state.df)

            for key in [
                "X_train", "X_test", "y_train",
                "y_test", "scaler", "feature_columns"
            ]:
                st.session_state[key] = result[key]

            st.session_state.preprocessed = True

            st.success("✅ Preprocessing completed!")

        if st.session_state.preprocessed:

            cols = st.columns(5)

            labels = [
                "Missing Values",
                "Duplicates",
                "Scaling",
                "Train/Test Split",
                "SMOTE"
            ]

            for col, label in zip(cols, labels):
                with col:
                    st.markdown(
                        f'<div class="metric">'
                        f'<div class="metric-label">{label}</div>'
                        f'<div class="metric-value">✓</div>'
                        f'</div>',
                        unsafe_allow_html=True
                    )

            st.markdown("### Class Balance After SMOTE")

            counts = pd.Series(
                st.session_state.y_train
            ).value_counts()

            chart = pd.DataFrame(
                {"Transactions": counts},
            ).rename(index={0: "Genuine", 1: "Fraud"})

            st.bar_chart(chart)


# ---------------- MODEL ----------------
elif page == "Model Training":

    st.markdown('<div class="section-title">🤖 Model Training</div>',
                unsafe_allow_html=True)

    if not st.session_state.preprocessed:
        st.warning("Complete preprocessing first.")
    else:

        if st.button(
            "▶ Train Random Forest Model",
            use_container_width=True
        ):

            with st.spinner("Training model..."):

                model = train_model(
                    st.session_state.X_train,
                    st.session_state.y_train
                )

                metrics = get_metrics(
                    model,
                    st.session_state.X_test,
                    st.session_state.y_test
                )

            st.session_state.model = model
            st.session_state.metrics = metrics
            st.session_state.trained = True

            st.success("✅ Model trained successfully!")

        if st.session_state.trained:

            m = st.session_state.metrics

            c1, c2, c3, c4 = st.columns(4)

            for col, label, value in [
                (c1, "Accuracy", m["accuracy"]),
                (c2, "Precision", m["precision"]),
                (c3, "Recall", m["recall"]),
                (c4, "F1 Score", m["f1"])
            ]:
                with col:
                    st.markdown(
                        f'<div class="metric">'
                        f'<div class="metric-label">{label}</div>'
                        f'<div class="metric-value">{value:.2%}</div>'
                        f'</div>',
                        unsafe_allow_html=True
                    )


# ---------------- DETECTION ----------------
elif page == "Fraud Detection":

    st.markdown('<div class="section-title">🔎 Transaction Detection</div>',
                unsafe_allow_html=True)

    if not st.session_state.trained:
        st.warning("Train the model first.")
    else:

        df = st.session_state.df

        row_number = st.number_input(
            "Transaction Number",
            min_value=0,
            max_value=len(df) - 1,
            value=0
        )

        transaction = df.iloc[int(row_number)]

        st.markdown("### Transaction Details")

        st.dataframe(
            pd.DataFrame([transaction]),
            use_container_width=True
        )

        phone = st.text_input(
            "📱 User Mobile Number",
            placeholder="+91XXXXXXXXXX"
        )

        if st.button(
            "🚨 CHECK TRANSACTION",
            use_container_width=True
        ):

            result = predict_transaction(
                transaction,
                st.session_state.feature_columns,
                st.session_state.scaler,
                st.session_state.model
            )

            probability = result["probability"]

            if result["is_fraud"]:

                st.markdown(
                    f"""
                    <div class="fraud-box">
                        <h1>🚨 FRAUD DETECTED</h1>
                        <h2>Risk Level: HIGH</h2>
                        <p>Fraud Probability: <b>{probability:.2%}</b></p>
                        <p>⚠️ Suspicious transaction detected.</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                alert = {
                    "Transaction": int(row_number),
                    "Probability": f"{probability:.2%}",
                    "Status": "FRAUD"
                }

                add_alert(
                    st.session_state.history,
                    alert
                )

                if phone:

                    sent = send_fraud_sms(
                        phone,
                        probability
                    )

                    if sent:
                        st.success("📱 SMS alert sent successfully.")
                    else:
                        st.warning(
                            "SMS not sent. Configure Twilio credentials."
                        )

            else:

                st.markdown(
                    f"""
                    <div class="genuine-box">
                        <h1>✅ GENUINE TRANSACTION</h1>
                        <h2>Risk Level: LOW</h2>
                        <p>Fraud Probability: <b>{probability:.2%}</b></p>
                        <p>Transaction appears legitimate.</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                st.info(
                    "No SMS is generated for a genuine transaction."
                )


# ---------------- ALERT HISTORY ----------------
elif page == "Alert History":

    st.markdown('<div class="section-title">🚨 Alert History</div>',
                unsafe_allow_html=True)

    history = get_history(st.session_state.history)

    if not history:
        st.info("No fraud alerts generated yet.")
    else:
        st.dataframe(
            pd.DataFrame(history),
            use_container_width=True,
            hide_index=True
        )


# ---------------- REPORTS ----------------
elif page == "Reports":

    st.markdown('<div class="section-title">📈 Reports & Analytics</div>',
                unsafe_allow_html=True)

    if not st.session_state.trained:
        st.warning("Train the model first.")
    else:

        m = st.session_state.metrics

        data = pd.DataFrame({
            "Score": [
                m["accuracy"],
                m["precision"],
                m["recall"],
                m["f1"]
            ]
        }, index=[
            "Accuracy",
            "Precision",
            "Recall",
            "F1 Score"
        ])

        st.bar_chart(data)

        st.markdown("### Model Metrics")
        st.dataframe(
            data.style.format({"Score": "{:.2%}"}),
            use_container_width=True
        )
