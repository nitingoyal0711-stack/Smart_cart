import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans

st.set_page_config(page_title="SmartCart Clustering System", layout="wide")


@st.cache_data
def load_and_cluster_data(csv_path="smartcart_customers.csv", n_clusters=4):
    df = pd.read_csv(csv_path)

    # 1. Handle missing Income with median
    df["Income"] = df["Income"].fillna(df["Income"].median())

    # 2. Feature engineering (matching smartcart.ipynb)
    df["Age"] = 2026 - df["Year_Birth"]
    df["Dt_Customer"] = pd.to_datetime(df["Dt_Customer"], dayfirst=True)
    reference_date = df["Dt_Customer"].max()
    df["Customer_Tenure_Days"] = (reference_date - df["Dt_Customer"]).dt.days

    df["Total_Spending"] = (
        df["MntWines"]
        + df["MntFruits"]
        + df["MntMeatProducts"]
        + df["MntFishProducts"]
        + df["MntSweetProducts"]
        + df["MntGoldProds"]
    )
    df["Total_Children"] = df["Kidhome"] + df["Teenhome"]

    df["Education"] = df["Education"].replace({
        "Basic": "Undergraduate",
        "2n Cycle": "Undergraduate",
        "Graduation": "Graduate",
        "Master": "Postgraduate",
        "PhD": "Postgraduate",
    })
    df["Living_With"] = df["Marital_Status"].replace({
        "Married": "Partner",
        "Together": "Partner",
        "Single": "Alone",
        "Divorced": "Alone",
        "Widow": "Alone",
        "Absurd": "Alone",
        "YOLO": "Alone",
    })

    # 3. Remove extreme Age / Income outliers for clean clustering
    df = df[(df["Age"] < 90) & (df["Income"] < 200000)].copy()

    # 4. Select numeric features for clustering
    cluster_features = [
        "Age",
        "Income",
        "Total_Spending",
        "Total_Children",
        "Customer_Tenure_Days",
        "Recency",
        "NumWebPurchases",
        "NumStorePurchases",
        "NumWebVisitsMonth",
    ]
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(df[cluster_features])

    # 5. PCA (2D) for visualization
    pca = PCA(n_components=2, random_state=42)
    X_pca = pca.fit_transform(X_scaled)
    df["PCA1"] = X_pca[:, 0]
    df["PCA2"] = X_pca[:, 1]

    # 6. K-Means clustering
    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    df["Cluster"] = kmeans.fit_predict(X_scaled)

    return df, cluster_features, scaler, pca, kmeans


# --- UI Header ---
st.title("SmartCart Customer Segmentation System")
st.write(
    "Interactive dashboard demonstrating unsupervised machine learning "
    "(K-Means + PCA) for personalized e-commerce marketing."
)

# --- Sidebar Controls ---
st.sidebar.header("Model Settings")
n_clusters = st.sidebar.slider("Number of Clusters (K)", 2, 6, 4)

try:
    df, cluster_features, scaler, pca, kmeans = load_and_cluster_data(
        "smartcart_customers.csv", n_clusters=n_clusters
    )
except FileNotFoundError:
    st.error(
        "Could not find `smartcart_customers.csv`. "
        "Place it in the same folder as `app.py`."
    )
    st.stop()

# --- Sidebar: Live Customer Predictor ---
st.sidebar.header("Predict Customer Segment")
in_age = st.sidebar.slider("Age", 20, 85, 45)
in_income = st.sidebar.number_input("Yearly Income", 5000, 180000, 55000, step=1000)
in_spending = st.sidebar.number_input("Total Spending (2 yrs)", 0, 2500, 600, step=50)
in_children = st.sidebar.selectbox("Total Children", [0, 1, 2, 3], index=1)
in_tenure = st.sidebar.slider("Tenure (Days)", 0, 700, 350)
in_recency = st.sidebar.slider("Recency (Days since last buy)", 0, 100, 30)
in_web = st.sidebar.slider("Web Purchases", 0, 15, 4)
in_store = st.sidebar.slider("Store Purchases", 0, 15, 5)
in_visits = st.sidebar.slider("Web Visits / Month", 0, 15, 5)

user_input = pd.DataFrame(
    [[in_age, in_income, in_spending, in_children, in_tenure,
      in_recency, in_web, in_store, in_visits]],
    columns=cluster_features,
)
user_scaled = scaler.transform(user_input)
user_cluster = int(kmeans.predict(user_scaled)[0])
user_pca = pca.transform(user_scaled)

# --- Main Tabs ---
tab1, tab2, tab3 = st.tabs(["Cluster Overview", "PCA Visualization", "Cluster Profiles"])

with tab1:
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Customers Analyzed", len(df))
    col2.metric("Clusters (K)", n_clusters)
    col3.metric("Predicted Segment", f"Cluster {user_cluster}")
    col4.metric("Avg. Total Spending", f"{df['Total_Spending'].mean():.0f}")

    st.subheader("Cluster Size Distribution")
    st.bar_chart(df["Cluster"].value_counts().sort_index())

    st.subheader("Sample Segmented Data")
    display_cols = [
        "Age", "Education", "Living_With", "Income",
        "Total_Spending", "Total_Children", "Recency", "Cluster"
    ]
    st.dataframe(df[display_cols].head(10), use_container_width=True)

with tab2:
    st.subheader("2D PCA Projection of Customer Clusters")
    fig, ax = plt.subplots(figsize=(8, 5))
    scatter = ax.scatter(
        df["PCA1"], df["PCA2"], c=df["Cluster"], cmap="tab10", alpha=0.65, s=25
    )
    ax.scatter(
        user_pca[0, 0], user_pca[0, 1],
        c="red", s=180, marker="*", edgecolor="black", label="Simulated Customer"
    )
    ax.set_xlabel(f"PCA 1 ({pca.explained_variance_ratio_[0]*100:.1f}% variance)")
    ax.set_ylabel(f"PCA 2 ({pca.explained_variance_ratio_[1]*100:.1f}% variance)")
    ax.legend()
    plt.colorbar(scatter, ax=ax, label="Cluster")
    st.pyplot(fig)

with tab3:
    st.subheader("Average Profile per Cluster")
    profile = df.groupby("Cluster")[
        ["Age", "Income", "Total_Spending", "Total_Children",
         "Customer_Tenure_Days", "Recency", "NumWebVisitsMonth"]
    ].mean().round(1)
    st.dataframe(profile, use_container_width=True)

    st.info(
        f"**Simulated Customer Result:** Based on the sidebar inputs, this customer "
        f"falls into **Cluster {user_cluster}**. Compare their Income ({in_income}) and "
        f"Spending ({in_spending}) against the Cluster {user_cluster} row above."
    )
