import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Amazon UAE Dashboard",layout="wide")
@st.cache_data
def load():
    return pd.read_csv("amazon_uae_sales.csv",parse_dates=["Order_Date"])
df=load()
st.sidebar.header("Filters")
cats=st.sidebar.multiselect("Category",df.Category.unique(),default=list(df.Category.unique()))
ems=st.sidebar.multiselect("Emirate",df.Emirate.unique(),default=list(df.Emirate.unique()))
d=df[df.Category.isin(cats)&df.Emirate.isin(ems)]
c1,c2,c3,c4=st.columns(4)
c1.metric("Revenue (AED)",f"{d.Sales.sum():,.0f}")
c2.metric("Profit (AED)",f"{d.Profit.sum():,.0f}")
c3.metric("Orders",len(d))
c4.metric("Avg Rating",f"{d.Rating.mean():.2f}")
st.plotly_chart(px.line(d.groupby("Month",sort=False)["Sales"].sum().reset_index(),x="Month",y="Sales",title="Monthly Sales"),use_container_width=True)
col1,col2=st.columns(2)
with col1:
 st.plotly_chart(px.bar(d.groupby("Category")["Sales"].sum().reset_index(),x="Category",y="Sales",title="Sales by Category"),use_container_width=True)
with col2:
 st.plotly_chart(px.pie(d,names="Payment_Method",title="Payment Methods"),use_container_width=True)
st.plotly_chart(px.bar(d.groupby("Emirate")["Sales"].sum().reset_index(),x="Emirate",y="Sales",title="Sales by Emirate"),use_container_width=True)
st.dataframe(d.head(100),use_container_width=True)
st.download_button("Download Filtered CSV",d.to_csv(index=False),"filtered_sales.csv","text/csv")
