import streamlit as st
import time

st.set_page_config(layout="wide")
st.header('Day 19: How to layout your stremlit app')
st.write('Display the page layout in the `wide` mode')

st.subheader('st.expander')
with st.expander('About this app'):
    st.write('This app shows the various ways on how you can layout your Streamlit app.')
    st.image('https://streamlit.io/images/brand/streamlit-logo-secondary-colormark-darktext.png', width=250)

st.sidebar.header('st.sidebar')
user_name = st.sidebar.text_input('What is your name?')
user_emoji = st.sidebar.selectbox('Choose an emoji', ['', '😄', '😆', '😊', '😍', '😴', '😕', '😱'])
user_food= st.sidebar.selectbox('What is your favorite food?', ['', 'Tom Yum Kung', 'Burrito', 'Lasagna', 'Hamburger', 'Piza'])

st.subheader('st.columns')
col1, col2, col3 = st.columns(3)

with col1:
    if user_name != '':
        st.write(f'Hello {user_name}!')
    else:
        st.write('Please enter your **name**!')

with col2:
    if user_emoji != '':
        st.write(f'Your favorite emoji is {user_emoji}')
    else:
        st.write('Please select your **favorite emoji**!')

with col3:
    if user_food != '':
        st.write(f'Your favorite food is **{user_food}**')
    else:
        st.write('Please select your **favorite food**!')

st.header('Day 21: st.progress')

with st.expander('About this app'):
    st.write('You can now display the progress of your calculations in a Streamlit app with the `st.progress` command.')

my_bar = st.progress(1)
for percent_complete in range(100):
    time.sleep(0.05)
    my_bar.progress(percent_complete + 1)
st.balloons()