
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="DhanRakshak AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------
# CUSTOM CSS
# --------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #0b1120;
    color: #ffffff;
}

[data-testid="stMetric"] {
    background-color: #172238;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #263650;
}

[data-testid="stMetricValue"] {
    color: #38bdf8;
}

h1 {
    color: #38bdf8;
}

h2, h3 {
    color: #7dd3fc;
}

section[data-testid="stSidebar"] {
    background-color: #111c30;
}

.stButton > button {
    background-color: #0284c7;
    color: white;
    border-radius: 8px;
    border: none;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------
# LOAD DATASET
# --------------------------------

@st.cache_data
def load_data():
    return pd.read_csv("creditcard.csv")


# --------------------------------
# HEADER
# --------------------------------

st.title("🛡️ DhanRakshak AI")

st.subheader(
    "AI-Powered Payment Fraud Detection & Monitoring System"
)

st.markdown(
    "Protecting Every Transaction, Securing Every Rupee."
)

st.markdown("---")


# --------------------------------
# SIDEBAR
# --------------------------------

st.sidebar.title("🛡️ DhanRakshak AI")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Fraud Analytics",
        "Transaction Monitoring",
        "Fraud Alerts",
        "About Project"
    ]
)


# --------------------------------
# MAIN APPLICATION
# --------------------------------

try:

    df = load_data()

    total_transactions = len(df)

    fraud_transactions = int(df["Class"].sum())

    normal_transactions = (
        total_transactions - fraud_transactions
    )

    fraud_rate = (
        fraud_transactions / total_transactions * 100
        if total_transactions > 0 else 0
    )


    # --------------------------------
    # DASHBOARD
    # --------------------------------

    if page == "Dashboard":

        st.header("📊 Dashboard Overview")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Transactions",
            f"{total_transactions:,}"
        )

        col2.metric(
            "Normal Transactions",
            f"{normal_transactions:,}"
        )

        col3.metric(
            "Fraud Transactions",
            f"{fraud_transactions:,}"
        )

        col4.metric(
            "Fraud Rate",
            f"{fraud_rate:.2f}%"
        )

        st.markdown("---")

        st.header("📈 Transaction Distribution")

        chart1, chart2 = st.columns(2)

        with chart1:

            st.subheader("Normal vs Fraud")

            fig, ax = plt.subplots()

            ax.pie(
                [normal_transactions, fraud_transactions],
                labels=["Normal", "Fraud"],
                autopct="%1.2f%%",
                startangle=90
            )

            ax.axis("equal")

            st.pyplot(fig)

            plt.close(fig)

        with chart2:

            st.subheader("Transaction Class Distribution")

            fig, ax = plt.subplots()

            sns.countplot(
                data=df,
                x="Class",
                hue="Class",
                palette=["#38bdf8", "#ef4444"],
                legend=False,
                ax=ax
            )

            ax.set_xticks(
                [0, 1],
                ["Normal", "Fraud"]
            )

            ax.set_xlabel("Transaction Type")

            ax.set_ylabel("Number of Transactions")

            st.pyplot(fig)

            plt.close(fig)

        st.markdown("---")

        st.subheader("📋 Recent Transactions")

        st.dataframe(
            df.head(10),
            use_container_width=True
        )


    # --------------------------------
    # FRAUD ANALYTICS
    # --------------------------------

    elif page == "Fraud Analytics":

        st.header("📈 Fraud Analytics")

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Total Fraud Cases",
                f"{fraud_transactions:,}"
            )

        with col2:

            st.metric(
                "Fraud Percentage",
                f"{fraud_rate:.2f}%"
            )

        st.markdown("---")

        st.subheader("Transaction Amount Analysis")

        fig, ax = plt.subplots()

        sns.boxplot(
            data=df,
            x="Class",
            y="Amount",
            hue="Class",
            palette=["#38bdf8", "#ef4444"],
            legend=False,
            ax=ax
        )

        ax.set_xticks(
            [0, 1],
            ["Normal", "Fraud"]
        )

        ax.set_xlabel("Transaction Type")

        ax.set_ylabel("Transaction Amount")

        st.pyplot(fig)

        plt.close(fig)

        st.subheader("Fraud Transaction Amount Statistics")

        st.dataframe(
            df.groupby("Class")["Amount"].describe(),
            use_container_width=True
        )


    # --------------------------------
    # TRANSACTION MONITORING
    # --------------------------------

    elif page == "Transaction Monitoring":

        st.header("🔍 Transaction Monitoring")

        transaction_type = st.selectbox(
            "Select Transaction Type",
            ["All", "Normal", "Fraud"]
        )

        if transaction_type == "Normal":

            filtered_df = df[df["Class"] == 0]

        elif transaction_type == "Fraud":

            filtered_df = df[df["Class"] == 1]

        else:

            filtered_df = df

        st.write(
            f"Showing {len(filtered_df):,} transactions"
        )

        st.dataframe(
            filtered_df,
            use_container_width=True
        )


    # --------------------------------
    # FRAUD ALERTS
    # --------------------------------

    elif page == "Fraud Alerts":

        st.header("🚨 Fraud Detection Alerts")

        fraud_df = df[df["Class"] == 1]

        st.error(
            f"⚠️ {len(fraud_df):,} fraudulent transactions "
            "found in the dataset."
        )

        st.subheader("Flagged Transactions")

        st.dataframe(
            fraud_df.head(100),
            use_container_width=True
        )

        st.markdown("---")

        st.subheader("High Value Fraud Transactions")

        high_value_fraud = fraud_df[
            fraud_df["Amount"] > fraud_df["Amount"].median()
        ]

        st.write(
            f"High-value flagged transactions: "
            f"{len(high_value_fraud):,}"
        )

        st.dataframe(
            high_value_fraud,
            use_container_width=True
        )


    # --------------------------------
    # ABOUT PROJECT
    # --------------------------------

    elif page == "About Project":

        st.header("ℹ️ About DhanRakshak AI")

        st.write("""
        **DhanRakshak AI** is an AI-powered payment fraud
        detection and monitoring project.

        The project aims to identify suspicious financial
        transactions and help improve transaction security.

        ### Key Features

        - Payment Transaction Monitoring
        - Fraud Analytics
        - Normal vs Fraud Classification
        - Suspicious Transaction Alerts
        - Transaction Amount Analysis

        ### Technologies Used

        - Python
        - Streamlit
        - Pandas
        - Matplotlib
        - Seaborn
        - Machine Learning (planned integration)

        ### Dataset

        Credit Card Fraud Detection Dataset.
        """)

        st.success(
            "Protecting Every Transaction, Securing Every Rupee."
        )


# --------------------------------
# ERROR HANDLING
# --------------------------------

except FileNotFoundError:

    st.error(
        "Dataset not found! Please add creditcard.csv "
        "to the project directory."
    )

except Exception as e:

    st.error(f"Something went wrong: {e}")


# --------------------------------
# FOOTER
# --------------------------------

st.markdown("---")

st.caption(
    "🛡️ DhanRakshak AI | Intelligent Financial Fraud Detection"
)
