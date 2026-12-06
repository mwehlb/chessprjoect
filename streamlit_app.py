import streamlit as st
import pandas as pd

st.title("Mongolian Chess Players")
df = pd.read_csv("mongolian_players_raw.csv")
st.dataframe(df)
