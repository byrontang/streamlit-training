import streamlit as st

st.title('Day 25: st.session_state')

# We define access to a Streamlit app in a browser tab as a session. 
# For each browser tab that connects to the Streamlit server, a new session is created. 
# Streamlit reruns your script from top to bottom every time you interact with your app. 
# Each reruns takes place in a blank slate: no variables are shared between runs.

# Session State is a way to share variables between reruns, for each user session. 
# In addition to the ability to store and persist state, 
# Streamlit also exposes the ability to manipulate state using Callbacks.

def lbs_to_kg():
    st.session_state.kg = st.session_state.lbs * 0.453592
def kg_to_lbs():
    st.session_state.lbs = st.session_state.kg / 0.453592

st.header('Input')
col1, spacer, col2 = st.columns([2,1,2])
with col1:
    pounds = st.number_input('Pounds', key='lbs', on_change=lbs_to_kg)
with col2:
    kilograms = st.number_input('Kilograms', key='kg', on_change=kg_to_lbs)

st.markdown('The above 2 custom functions will be called upon as soon as a numerical value is entered into the number box created using the `st.number_input` command. Notice how the `on_change` option specifies the 2 custom functions `lbs_to_kg` and `kg_to_lbs`).')
st.markdown('In a nutshell, upon entering a number into the `st.number_input` box the number is converted by these custom functions.')
st.markdown('Finally, the weight values in `kg` and `lbs` units as stored in the session state as `st.session_state.kg` and `st.session_state.lbs` will be printed out via `st.write`')


st.header('Output')
st.write("st.session_state.lbs: ", st.session_state)