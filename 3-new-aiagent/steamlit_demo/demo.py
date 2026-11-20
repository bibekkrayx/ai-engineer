import streamlit as st

st.sidebar.subheader("AI Engineer Learning")
section = st.sidebar.radio("Select", ["Home","Code", "Note", "ChatUI"])

if section == "Home":
    st.header("AI Engineer")
    st.subheader(section)

    st.metric(label="Accuracy", value=4545, delta=1)

    left, right = st.columns(2)
    with left:
        st.markdown("this is left")
    with right:
        st.markdown("this is right")
    
    mybutton = st.button("HI BIBEK")


if section == "Note":
    st.header("Note")
    st.markdown (
        """
         - this is note section
        """
    )
    
    name = st.text_input("Enter your name")
    slider = st.slider("Select a value", 0, 100, 10)
    
    button = st.button("Submit")
    count_button_up = st.button("Count Up")
    count_button_down = st.button("Count Down")
    
    if st.session_state.get("count") is None:
        st.session_state.count = 0
    
    if button:
        st.success(f"Hello {name}, you selected {slider}")
    
    if count_button_up:
        st.session_state.count += 1
    
    if count_button_down:
        st.session_state.count -= 1
        
    st.metric(label="Count Up", value=st.session_state.count)
    
    if "note" not in st.session_state:
        st.session_state.note = []
        
    note_input = st.text_area("Enter your note")
    
    note_button = st.button("Add Note")
    
    if note_button and note_input.strip():
        st.session_state.note.append(note_input.strip())
    
    if st.session_state.note:
        st.subheader("Notes")
        for note in st.session_state.note:
            st.write(note)
    else:
        st.info("No notes added yet.")
        
# chatui

if section == "ChatUI":
    st.header("ChatUI")
    st.markdown(
        """
        ChatUI is a user interface that allows users to interact with a chatbot.
        """
    )
    
    st.chat_input("Type your message here...", key="chat_input")