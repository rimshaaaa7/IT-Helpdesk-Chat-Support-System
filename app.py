import streamlit as st

st.title("💬 IT Helpdesk Chat Support")

role = st.sidebar.selectbox("Select Role", ["User", "Admin"])

if "chat" not in st.session_state:
    st.session_state.chat = []

message = st.text_input("Enter Message")

if st.button("Send"):
    st.session_state.chat.append((role, message))

for sender, msg in st.session_state.chat:
    if sender == "User":
        st.write(f"👤 **User:** {msg}")
    else:
        st.write(f"🛠 **Admin:** {msg}")
