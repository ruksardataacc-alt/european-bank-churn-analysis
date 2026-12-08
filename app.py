
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Bank Customer Churn Analysis",
    layout="wide"
)

st.title("European Bank Customer Churn Analysis")
st.write("Data Analytics Internship Project")

st.header("Upload Customer Dataset")

file = st.file_uploader(
    "Upload your Excel dataset",
    type=["xlsx"]
)

if file is not None:
    df = pd.read_excel(file, sheet_name="Cleaned_Data")

    total = len(df)
    churned = int(df["Exited"].sum())
    retained = total - churned
    churn_rate = churned / total * 100 if total > 0 else 0

    st.subheader("Customer Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Customers", total)
    c2.metric("Churned Customers", churned)
    c3.metric("Retained Customers", retained)
    c4.metric("Churn Rate", f"{churn_rate:.2f}%")

    st.subheader("Customer Churn Distribution")

    fig, ax = plt.subplots()
    ax.pie(
        [churned, retained],
        labels=["Churned", "Retained"],
        autopct="%1.1f%%"
    )
    st.pyplot(fig)
    plt.close(fig)

    st.subheader("Churn Analysis by Geography")

    geo = df.groupby("Geography")["Exited"].mean() * 100
    st.bar_chart(geo)

    st.subheader("Churn Analysis by Gender")

    gender = df.groupby("Gender")["Exited"].mean() * 100
    st.bar_chart(gender)

    st.subheader("Churn Analysis by Age Group")

    age = df.groupby("Age_Group")["Exited"].mean() * 100
    st.bar_chart(age)

    st.subheader("Churn Analysis by Activity")

    activity = df.groupby("IsActiveMember")["Exited"].mean() * 100
    st.bar_chart(activity)

    st.subheader("Customer Data Preview")

    safe_columns = [
        "CreditScore",
        "Geography",
        "Gender",
        "Age",
        "Tenure",
        "Balance",
        "NumOfProducts",
        "HasCrCard",
        "IsActiveMember",
        "EstimatedSalary",
        "Exited",
        "Age_Group"
    ]

    st.dataframe(df[safe_columns].head(20))

    st.success("Customer churn analysis completed!")

else:
    st.info("Please upload your Excel dataset to begin analysis.")
