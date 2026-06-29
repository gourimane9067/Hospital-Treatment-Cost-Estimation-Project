import numpy as np
import pandas as pd
import streamlit as st
import pickle as pkl

df=pd.read_csv("final.csv")

st.title("Hostpital Treatment Cost Estimation Project")

ages=sorted(df["age"].unique())
age=st.sidebar.selectbox("select age",ages)
Sex=sorted(df["sex"].unique())
sex=st.sidebar.selectbox("select sex",Sex)
bmi=st.sidebar.number_input("Enter bmi ",min_value=15.96
,max_value=53.13)
smoker=st.sidebar.selectbox("select one",["yes","no"])
region=st.sidebar.selectbox("Enter region",["southeast","southwest","notheast","northwest"])
children=st.sidebar.number_input("select count",min_value=0,max_value=4)

if st.sidebar.button("Predict Cost"):
    model = pkl.load(open("pipe.pkl", "rb+"))
    data = [[age, sex, bmi, smoker,region,children]]
    columns = ['age', 'sex', 'bmi', 'smoker', 'region','children']
    df = pd.DataFrame(data, columns=columns)
    st.write(df)
    result = model.predict(df)
    st.write("Predicted cost:", round(result[0,0]))