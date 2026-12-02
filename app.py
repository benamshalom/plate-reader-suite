"""This application has moved. The current version runs from the tht-suite repository."""

import streamlit as st

APP_NAME = "Plate Reader Suite"
NEW_URL = "https://tht-suite-home.streamlit.app/"

st.set_page_config(page_title=f"{APP_NAME} has moved | Beck–Barkai Lab", page_icon="➡️", layout="centered")
st.title(f"{APP_NAME} has moved")
st.write("This address is no longer in use.")
st.link_button(f"Open {APP_NAME}", NEW_URL, type="primary")
st.caption(f"New address: {NEW_URL} · please update your bookmarks.")
