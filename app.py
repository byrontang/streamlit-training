import numpy as np
import altair as alt
import pandas as pd
import streamlit as st

st.title("Day 1 to Day 7")

st.write("Hello! I built my first app.")

st.header('st.button')

if st.button('Say hello'):
    st.write('Why hello there')
else:
    st.write('Goodbye')

# Day 5
st.write('Hello, *World!* :sunglasses:')
st.write(1234)

df = pd.DataFrame({
    'first column': [1, 2, 3, 4],
    'second column': [10, 20, 30, 40]
})
st.write(df)

df2 = pd.DataFrame(
    np.random.randn(200, 3),
    columns=['a', 'b', 'c']
)
c = alt.Chart(df2).mark_circle().encode(
    x='a', y='b', size='c', color='c', tooltip=['a', 'b', 'c']
)
st.write(c)

st.markdown('## Sign up for Streamlit Community Cloud')
st.markdown('You can easily sign up for [Streamlit Community Cloud](https://streamlit.io/cloud) by simply logging in with Google or GitHub account.')
st.markdown('## Deploy a Streamlit app')
st.text('To deploy a Streamlit app, do the following:')
st.markdown('1. Sign in with GitHub or Gmail credentials')
st.markdown('2. Pick a repo, branch and file')
st.markdown('3. Click Deploy')
st.text('Then any time you do a git push your app will update immediately')