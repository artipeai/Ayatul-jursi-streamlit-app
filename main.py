import streamlit as st
from kursi import Kursi
from PIL import Image

appx = Kursi() #AYATUL KURSI initialized

#app ui
st.sidebar.image(appx.logo_path ,width=50) #app logo
st.sidebar.title(appx.name) #app name
st.sidebar.success(f"version: {appx.version}") #app version

#app developer
st.sidebar.title("Meet developer")
st.sidebar.image(appx.my_image_path, width=200) #my image
st.sidebar.success(f"Developer: {appx.dev}")
st.sidebar.success(f"Whatsapp: {appx.whatsapp}")

#Main app ui
st.image(appx.logo_path ,width=100)
st.subheader("Assalamualykum!")

st.success("Listen:")
st.audio(appx.kursi_audio)

#ayatul kursi section
st.success("Arabic: ")
st.subheader(appx.arabic())

st.success("Bangla: ")
st.subheader(appx.bangla())

st.success("Meaning: ")
st.subheader(appx.meaning())