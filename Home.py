import streamlit as st
import pandas as pd
st.set_page_config(layout='wide')

col1, col2 = st.columns(2)
with col1:
    st.image('images/photo.jpg')

with col2:
    st.header("catashiro31")
    content = ("Hi, My birth name is Do Van Tien! "
               "I'm from Ha Noi, Viet Nam"
               "I am a Python Programmer. "
               "I am studying in University majoring in Information Technology. "
               "I have skills in Competitive Programming, Data Science, Python Programming and AI model building")
    st.info(content)
    st.write("[Github](https://github.com/catashiro31)")
    st.write("[Codeforces](https://codeforces.com/profile/catashiro31)")
    st.write("[Kaggle](https://www.kaggle.com/catashiro31)")
    st.write("Below you can find some of the apps. I have built in Python. Feel free to contact me!")

data = pd.read_csv('data.csv',sep=';')
for index in range(0,20,2):
    left, right = st.columns(2)
    with left:
        st.header(data['title'][index])
        st.write(data['description'][index])
        st.write(f"[Source Code]({data['url'][index]})")
        st.image(f"images/{data['image'][index]}")
    with right:
        st.header(data['title'][index+1])
        st.write(data['description'][index+1])
        st.write(f"[Source Code]({data['url'][index+1]})")
        st.image(f"images/{data['image'][index+1]}")