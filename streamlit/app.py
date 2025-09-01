#treamlit is much easier for UI because you don’t need to write HTML templates or routes — it runs 
# everything in one Python file.

import streamlit as st
import pandas as pd
import numpy as np

#Title of the application
st.title("hello streamlit")

#simple text
st.write("simple text")

df=pd.DataFrame({
    'First_colum':[1,2,3,4],
    'second column':[6,7,8,9]
})

#display dataframe

st.write("here is dataframe")
st.write(df)


#create line chart

chart_data=pd.DataFrame(
    np.random.randn(20,3),columns=['a','b','c']
)
st.line_chart(chart_data)