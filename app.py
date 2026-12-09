import streamlit as st
import pandas as pd

# page
st.set_page_config(
    page_title="E-Commerce KPI Dashboard",
    layout="wide")

# title
st.title("E-Commerce KPI Dashboard")
# read data
df = pd.read_csv("orders.csv")
# show data
st.subheader("Order Data") # show little headtitle
st.dataframe(df) # show order num
# Show number of records
st.write("Total records:", len(df)) # len-count number
