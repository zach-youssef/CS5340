import streamlit as st
from util import init_data

if 'mock_data' not in st.session_state:
    init_data()

st.session_state['mock_data'] = st.data_editor(st.session_state['mock_data'], num_rows='dynamic')
if st.button("Save video list"):
    st.session_state['mock_data'].to_csv('data/videos.csv', index=False)

st.session_state['config'] = st.data_editor(st.session_state['config'])
if st.button("Save config"):
    st.session_state['config'].to_csv('data/config.csv', index=False)
