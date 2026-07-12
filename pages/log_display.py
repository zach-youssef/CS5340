import streamlit as st
import graphviz
import pandas as pd

graph = graphviz.Digraph()

graph.edge('feed', 'video', label='Select')
graph.edge('video', 'feed', label='Return_to_Feed')
graph.edge('video', 'exit', label='Quit_Video')
graph.edge('video', 'video', label='Watch_Next')

graph.edge('feed', 'feed_end', label='Feed_End')
graph.edge('feed_end', 'feed', label='Load_More')
graph.edge('feed_end', 'exit', label='Quit_Feed')

st.graphviz_chart(graph)

st.dataframe(pd.read_csv('data/flow_log.csv'))