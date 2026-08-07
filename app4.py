import streamlit as st

st.header('Day 22: st.form')
st.subheader('1. Example of using `with` notation')
st.write('Coffee machine')

with st.form('my_form'):
    st.subheader('**Order your coffee**')

    # Input widgets
    coffee_bean_val = st.selectbox('Coffee bean', ['Arabica', 'Robusta'])
    coffee_roast_val = st.selectbox('Coffee roast', ['Light', 'Medium', 'Dark'])
    brewing_val = st.selectbox('Brewing method', ['Aeropress', 'Drip', 'French press', 'Moka pot', 'Siphon'])
    serving_type_val = st.selectbox('Serving format', ['Hot', 'Iced', 'Frappe'])
    milk_val = st.select_slider('Milk intensity', ['None', 'Low', 'Medium', 'High'])
    owncup_val = st.checkbox('Bring own cup')

    # Every form must have a submit button.
    submitted = st.form_submit_button('Submit')

if submitted:
    st.markdown(f'''
         ☕ You have ordered:
        - Coffee bean: `{coffee_bean_val}`
        - Coffee roast: `{coffee_roast_val}`
        - Brewing: `{brewing_val}`
        - Serving type: `{serving_type_val}`
        - Milk: `{milk_val}`
        - Bring own cup: `{owncup_val}`   
    ''')
else:
    st.write('Place your order!')

# Short exapmple of using an object notation
st.subheader('2. Example of using object notation')

form = st.form('my_form2')
selected_val = form.slider('Select a value')
form.form_submit_button('Submit')

st.write('Selected value: ', selected_val)

# Day 22 
# Day 23 Run only
# Day 24 Run only
# Day 25
# Day 26 Run only
# Day 27 Run and decide
# Day 28 Run and decide
# Day 29 Won't do
# Day 30 Run only