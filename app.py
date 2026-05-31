import streamlit as st
import pandas as pd
import os
import matplotlib.pyplot as plt
from datetime import datetime

# Page Title
st.title("💰 Smart Personal Finance & Expense Analytics System")

# Show Today's Date
st.write("Today's Date:", datetime.now().strftime("%Y-%m-%d"))

file_name = "expenses.csv"

# Create CSV if it doesn't exist
if not os.path.exists(file_name):
    pd.DataFrame(
        columns=["Date", "Amount", "Category"]
    ).to_csv(file_name, index=False)

# -----------------------
# Add Expense Section
# -----------------------

st.header("➕ Add Expense")

amount = st.number_input(
    "Enter Amount",
    min_value=0.0,
    step=1.0
)

category = st.selectbox(
    "Select Category",
    [
        "Food",
        "Travel",
        "Shopping",
        "Education",
        "Entertainment",
        "Rent",
        "Other"
    ]
)

if st.button("Add Expense"):

    date = datetime.now().strftime("%Y-%m-%d")

    new_expense = pd.DataFrame(
        [[date, amount, category]],
        columns=["Date", "Amount", "Category"]
    )

    new_expense.to_csv(
        file_name,
        mode="a",
        header=False,
        index=False
    )

    st.success("✅ Expense Added Successfully!")

# -----------------------
# View Expenses
# -----------------------

st.header("📋 Expense Records")

df = pd.read_csv(file_name)

st.dataframe(df)

# -----------------------
# Total Expense
# -----------------------

if not df.empty:

    total = df["Amount"].sum()

    st.subheader(f"💵 Total Expenses: ₹{total}")

# -----------------------
# Dashboard Metrics
# -----------------------

if not df.empty:

    summary = (
        df.groupby("Category")["Amount"]
        .sum()
        .reset_index()
    )

    col1, col2 = st.columns(2)

    col1.metric(
        "Total Expenses",
        f"₹{total}"
    )

    col2.metric(
        "Categories",
        len(summary)
    )

# -----------------------
# Category Summary
# -----------------------

if not df.empty:

    st.header("📊 Category Summary")

    summary = (
        df.groupby("Category")["Amount"]
        .sum()
        .reset_index()
    )

    st.dataframe(summary)

# -----------------------
# Bar Chart
# -----------------------

if not df.empty:

    st.header("📈 Expense Bar Chart")

    bar_data = summary.set_index("Category")

    st.bar_chart(bar_data)

# -----------------------
# Pie Chart
# -----------------------

if not df.empty:

    st.header("🥧 Expense Distribution")

    fig, ax = plt.subplots()

    summary.set_index("Category")["Amount"].plot.pie(
        autopct="%1.1f%%",
        ax=ax
    )

    ax.set_ylabel("")

    st.pyplot(fig)

# -----------------------
# Budget Analysis
# -----------------------

if not df.empty:

    st.header("💰 Budget Analysis")

    income = st.number_input(
        "Enter Monthly Income",
        min_value=0.0,
        step=100.0
    )

    expenses = df["Amount"].sum()

    savings = income - expenses

    st.write(f"Total Expenses: ₹{expenses}")
    st.write(f"Estimated Savings: ₹{savings}")

    if savings < 0:
        st.error("⚠️ Budget Exceeded!")
    else:
        st.success("✅ Good Budget Management!")

# -----------------------
# Download Report
# -----------------------

if not df.empty:

    st.header("📥 Download Report")

    csv = df.to_csv(index=False)

    st.download_button(
        label="Download Expense Report",
        data=csv,
        file_name="expense_report.csv",
        mime="text/csv"
    )