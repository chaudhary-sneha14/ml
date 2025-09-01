import streamlit as st
import pandas as pd
import numpy as np

#Title of the application
st.title("hello streamlit")


name=st.text_input("Enter the name")

age=st.slider('Select your age',0,100,25)

st.write(f'age' , {age})

if name:
    st.write(f"Hello" , {name})

# Create a checkbox
if st.checkbox("Show message"):
    st.write("✅ You checked the box!")

# Another example with state
agree = st.checkbox("I agree to the terms and conditions")

if agree:
    st.write("Great! You agreed 🎉")
else:
    st.write("Please check the box to continue ❌")    