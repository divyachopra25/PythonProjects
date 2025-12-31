import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

df=pd.read_csv("happy.csv")
st.title("In search for Happiness")
x_val=st.selectbox("Select data for x-axis", ("gdp", "generosity","happiness"))
y_val=st.selectbox("Select data for y-axis", ("gdp", "generosity","happiness"))

match x_val:
    case "happiness":
        df_x=df["happiness"]
    case "gdp":
        df_x=df["gdp"]
    case "generosity":
        df_x=df["generosity"]

match y_val:
    case "happiness":
        df_y=df["happiness"]
    case "gdp":
        df_y=df["gdp"]
    case "generosity":
        df_y=df["generosity"]

figure=px.scatter(x=df_x,y=df_y, labels={"x": x_val, "y":y_val})
st.plotly_chart(figure)