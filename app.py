import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Load Data
df = pd.read_csv("bank_customers_features.csv")

# Add Age Group column
def categorize_age(age):
    if age < 30:
        return 'Under 30'
    elif age < 40:
        return '30-39'
    elif age < 50:
        return '40-49'
    elif age < 60:
        return '50-59'
    else:
        return '60+'

df['Age Group'] = df['customer_age'].apply(categorize_age)

# Title
st.title("💳 Digital Banking Intelligence Dashboard")

# KPIs
st.metric("Total Customers", f"{len(df)}")
st.metric("Avg Engagement Score", f"{df['digital_engagement_score'].mean():.2f}")
st.metric("Churn Rate", f"{df['churn'].mean() * 100:.2f}%")

# Filters
age_group = st.sidebar.selectbox("Select Age Group", df['Age Group'].unique())
filtered_df = df[df['Age Group'] == age_group]

# Plotting example (Add more as needed)
st.subheader("Churn by Education Level")
chart_data = filtered_df.groupby("education_level")["churn"].mean().sort_values()
st.bar_chart(chart_data)
