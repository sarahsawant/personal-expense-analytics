
import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------
# 1. PAGE CONFIGURATION
# -----------------------------

st.set_page_config(
    page_title="Personal Expense Dashboard",
    page_icon="💰",
    layout="wide"
)

# -----------------------------
# 2. LOAD DATA
# -----------------------------

df = pd.read_csv("expenses.csv")

df["Date"] = pd.to_datetime(df["Date"])

# -----------------------------
# 3. DASHBOARD TITLE
# -----------------------------

st.title("💰 Personal Expense Dashboard")

st.write(
    "Analyse your spending habits "
    "and understand where your money goes."
)

st.divider()

# -----------------------------
# 4. SIDEBAR FILTER
# -----------------------------

st.sidebar.header("Filter Expenses")

categories = ["All"] + sorted(df["Category"].unique().tolist())

selected_category = st.sidebar.selectbox(
    "Select Category",
    categories
)

if selected_category != "All":
    filtered_df = df[df["Category"] == selected_category]
else:
    filtered_df = df.copy()

# -----------------------------
# 5. KEY PERFORMANCE INDICATORS
# -----------------------------

total_expense = filtered_df["Amount"].sum()

average_expense = filtered_df["Amount"].mean()

total_transactions = len(filtered_df)

if not filtered_df.empty:
    highest_category = (
        filtered_df.groupby("Category")["Amount"]
        .sum()
        .idxmax()
    )
else:
    highest_category = "N/A"

st.subheader("Spending Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Expenses", f"₹{total_expense:,.2f}")

col2.metric("Average Transaction", f"₹{average_expense:,.2f}")

col3.metric("Total Transactions", total_transactions)

col4.metric("Highest Spending Category", highest_category)

st.divider()

# -----------------------------
# 6. CATEGORY-WISE SPENDING
# -----------------------------

st.subheader("Spending by Category")

category_data = (
    filtered_df.groupby("Category", as_index=False)["Amount"]
    .sum()
)

if not category_data.empty:
    fig1 = px.pie(
        category_data,
        names="Category",
        values="Amount",
        hole=0.45,
        title="Category-wise Expense Distribution"
    )

    st.plotly_chart(fig1, use_container_width=True)

st.divider()

# -----------------------------
# 7. MONTHLY SPENDING
# -----------------------------

st.subheader("Monthly Spending Trend")

filtered_df = filtered_df.copy()

filtered_df["Month"] = (
    filtered_df["Date"].dt.to_period("M").astype(str)
)

monthly_data = (
    filtered_df.groupby("Month", as_index=False)["Amount"]
    .sum()
)

if not monthly_data.empty:
    fig2 = px.bar(
        monthly_data,
        x="Month",
        y="Amount",
        title="Monthly Expenses",
        labels={
            "Month": "Month",
            "Amount": "Amount (₹)"
        },
        text_auto=True
    )

    st.plotly_chart(fig2, use_container_width=True)

st.divider()

# -----------------------------
# 8. PAYMENT METHOD ANALYSIS
# -----------------------------

st.subheader("Spending by Payment Method")

payment_data = (
    filtered_df.groupby("Payment", as_index=False)["Amount"]
    .sum()
)

if not payment_data.empty:
    fig3 = px.bar(
        payment_data,
        x="Payment",
        y="Amount",
        color="Payment",
        title="Payment Method Distribution",
        labels={"Amount": "Amount (₹)"}
    )

    st.plotly_chart(fig3, use_container_width=True)

st.divider()

# -----------------------------
# 9. TRANSACTION HISTORY
# -----------------------------

st.subheader("Transaction History")

transaction_data = filtered_df.sort_values(
    by="Date",
    ascending=False
)

st.dataframe(
    transaction_data,
    use_container_width=True,
    hide_index=True
)

# -----------------------------
# 10. FOOTER
# -----------------------------

st.caption("Personal Expense Dashboard | Built using Python, Pandas, Streamlit and Plotly")
