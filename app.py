import streamlit as st
import pickle
import yaml
import numpy as np 

with open("config.yaml") as file:
    config = yaml.safe_load(file)

file_name = config["model_name"]

with open(file_name,"rb") as f:
    lr_model = pickle.load(f)

st.title("Flower Classification App Demo ")

sl = st.slider("Insert a sepal length",0.0,10.0)
sw = st.slider("Insert a sepal width",0.0,10.0)
pl = st.slider("Insert a sepal length",0.0,10.0)
pw= st.slider("Insert a sepal width",0.0,10.0)
if st.button("predict"):
    pred = ir_model.predict(np.array([[sl,sw,pl,pw]]))
    st.write("The flower is :",pred[0])