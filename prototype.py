import streamlit as st
import pandas as pd
from st_clickable_images import clickable_images
from util import *
from datetime import timedelta, datetime

# Helper functions

def sample_video():
    return st.session_state['mock_data'].sample()['video_id'].iloc[0]

def log_transition(name):
    st.session_state['session_log'][name].iloc[0] += 1

def load_feed():
    if 'feed' not in st.session_state:
        st.session_state["feed"] = []
    if st.session_state["current"] == 'load_feed':
        # TODO: How much to serve at a time?
        for _ in range(st.session_state['config']['videos_per_refresh'].iloc[0]):
            st.session_state["feed"].append(sample_video())
        st.session_state['current'] = 'scroll_feed'

def end_of_feed():
    st.write("You're all caught up. See additional recomendations?")
    yes, no = st.columns(2)
    if yes.button("Yes"):
        st.session_state['current'] = 'load_feed'
        log_transition('Feed_End')
        log_transition('Load_More')
        st.rerun()
    if no.button("No"):
        st.session_state['current'] = 'exit'
        log_transition('Feed_End')
        log_transition('Quit_Feed')
        st.rerun()

@st.fragment(run_every="1s")
def watch_timer():
    now = datetime.now()
    if 'watchtime' not in st.session_state:
        st.session_state['watchtime'] = timedelta(seconds=0)
        st.session_state['last_time'] = now
    elif st.session_state['last_time'] == None:
        st.session_state['last_time'] = now
    else:
        st.session_state['watchtime'] += now - st.session_state['last_time']
        st.session_state['last_time'] = now
    st.write(f"It's currently {now.strftime('%H:%M')}. Keep watching?")
    label, duration = st.columns(2)
    label.write("Time spent watching this session:")
    duration.write(st.session_state['watchtime'] - timedelta(microseconds=st.session_state['watchtime'].microseconds))
    label.write("Next video duration:")
    duration.write(get_video_duration(st.session_state['autoplay']))

# Page script
if 'mock_data' not in st.session_state:
    init_data()

if 'current' not in st.session_state:
    st.session_state['current'] = 'load_feed'

if st.session_state.current == "exit":
    st.write("Application Closed")

    if not st.session_state['logs_written']:
        st.session_state['session_log']['Watchtime_Seconds'].iloc[0] = st.session_state['watchtime'].total_seconds()
        pd.concat([pd.read_csv('data/flow_log.csv'), st.session_state['session_log']]).to_csv('data/flow_log.csv', index=False)
        st.session_state['logs_written'] = True

    st.stop()

st.header("Video Feed Prototype")

if st.session_state.current in ['load_feed', 'scroll_feed']:
    load_feed()
    for i, video_id in enumerate(st.session_state['feed']):
        if clickable_images([get_thumbnail_url(video_id)], key=f"{i}") > -1:
            st.session_state["current"] = "watch"
            st.session_state["video"] = video_id
            st.session_state["autoplay"] = sample_video()
            log_transition('Select')
            st.rerun()
    end_of_feed()

if st.session_state.current == "watch":
    st.video(get_video_url(st.session_state["video"]), autoplay=True)
    watch_timer()
    exit, feed, next = st.columns(3)
    if exit.button("Exit"):
        st.session_state['current'] = 'exit'
        log_transition('Quit_Video')
        st.rerun()
    if next.button("Play Next"):
        st.session_state["video"] = st.session_state["autoplay"]
        st.session_state["autoplay"] = sample_video()
        log_transition('Watch_Next')
        st.rerun()
    if feed.button("Choose something else"):
        st.session_state['current'] = 'scroll_feed'
        st.session_state['last_time'] = None
        log_transition('Return_to_Feed')
        st.rerun()
    