import streamlit as st
from send_email import sending

st.set_page_config(layout='wide')
st.header("Contact Me")
with st.form(key="email_forms"):
    user_input = st.text_input("Your email address",placeholder="user@example.com")
    user_message = st.text_area("Your message",placeholder="Nothing.")
    message = f"""\
Subject: New email from {user_input}

From: {user_input}
{user_message}
"""
    user_clicked = st.form_submit_button("Submit")
    if user_clicked:
        sending(message)
        st.info("Your email was sent successfully!")