import streamlit as st
from datetime import time, datetime
import pandas as pd
import numpy as np

st.header('Day 8: st.slider')
age = st.slider('How old are you?', 0, 130, 25)
st.write("I'm ", age, 'years old')

st.subheader('Range Slider')
values = st.slider(
    'Select a range of values',
    0.0, 100.0, (25.0, 75.0)
)
st.write('Values:', values)

st.subheader('Range time slider')
appointment = st.slider(
    "Schedule your appointment:",
    value=(time(11, 30), time(12, 45))
)
st.write("You're scheduled for:", appointment)

st.subheader('Datetime slider')
start_time = st.slider(
    "When do you start?",
    value=datetime(2020, 1, 1, 9, 30),
    format="MM/DD/YY - hh:mm"
)
st.write("Start time:", start_time)

st.header('Day 9: st.selectbox')
chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=['a', 'b', 'c']
)
st.line_chart(chart_data)

st.header('Day 10: st.selectbox')
option = st.selectbox(
    'Which is your favorite color?', # The text that goes above the select widget
    ('Blue', 'Red', 'Green')
)
st.write('Your favorite color is ', option)

st.header('Day 11: st.multiselect')
options = st.multiselect(
    'What are your favorite colors',
    ['Green', 'Yellow', 'Red', 'Blue'],
    ['Yellow', 'Red'] # The default selected options
)
st.write('You selected:', options)

st.header('Day 12: st.checkbox')
st.write('What would you like to order?')
icecream = st.checkbox('Ice cream')
coffee = st.checkbox('Coffee')
cola = st.checkbox('Cola')

if icecream:
    st.write('Great! Here is your ice cream.')
if coffee:
    st.write('Great! Here is your coffee.')
if cola:
    st.write('Great! Here is your cola.')

st.header('Day 14: Streamlit Components')
st.markdown('Components are third-party Python modules that extend what\'s possible with Streamlit. There are several dozens of custom Streamlit components featured on Streamlit\'s [website](https://streamlit.io/components).')

st.header('Day 18: st.file_uploader')
st.write('Input CSV')

upload_file = st.file_uploader("Choose a file")
if upload_file is not None:
    df = pd.read_csv(upload_file)
    st.subheader('DataFrame')
    st.write(df)
    st.subheader('Descriptive Statistics')
    st.write(df.describe())
else:
    st.info('Upload a CSV file')
