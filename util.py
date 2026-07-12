import streamlit as st
import pandas as pd
import requests
import isodate

def init_data():
    st.session_state['mock_data'] = pd.read_csv('data/videos.csv')
    st.session_state['config'] = pd.read_csv('data/config.csv')
    st.session_state['session_log'] = pd.DataFrame({
        "Select": [0],
        "Return_to_Feed": [0],
        "Feed_End": [0],
        "Load_More": [0],
        "Watch_Next": [0],
        "Quit_Video": [0],
        "Quit_Feed": [0],
        "Watchtime_Seconds": [0]
    })
    st.session_state['logs_written'] = False

@st.cache_data
def get_thumbnail_url(video_id):
    return f"https://img.youtube.com/vi/{video_id}/0.jpg"

@st.cache_data
def get_video_url(video_id):
    return f"https://www.youtube.com/watch?v={video_id}"

@st.cache_data
def get_video_duration(video_id):
    request_url = f'https://www.googleapis.com/youtube/v3/videos?id={video_id}&part=contentDetails&key={st.secrets["YouTube_key"]}'
    contents = requests.get(request_url).json()
    return isodate.parse_duration(contents['items'][0]['contentDetails']['duration'])