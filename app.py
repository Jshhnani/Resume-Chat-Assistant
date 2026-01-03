#!/usr/bin/env python3
"""
Resume Chatbot - Streamlit UI
Interactive web interface for the resume chatbot
"""

import streamlit as st
import os
from dotenv import load_dotenv
from resume_chatbot import ResumeChatbot

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Resume Chatbot - Jaswanth Atupakam",
    page_icon="",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
    }
    .user-message {
        background-color: #e3f2fd;
        border-left: 4px solid #2196f3;
    }
    .assistant-message {
        background-color: #f5f5f5;
        border-left: 4px solid #4caf50;
    }
    .sidebar-info {
        background-color: #f0f7ff;
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if "chatbot" not in st.session_state:
    try:
        st.session_state.chatbot = ResumeChatbot()
        st.session_state.messages = []
        st.session_state.initialized = True
    except Exception as e:
        st.session_state.initialized = False
        st.session_state.error = str(e)

# Header
st.markdown('<div class="main-header">Resume Chatbot</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Ask me anything about Jaswanth Atupakam\'s professional background</div>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("###Candidate Info")
    
    if st.session_state.get("initialized"):
        profile = st.session_state.chatbot.profile_data
        
        st.markdown(f"""
        <div class="sidebar-info">
        <strong>Name:</strong> {profile['personal_info']['name']}<br>
        <strong>Title:</strong> {profile['personal_info']['title']}<br>
        <strong>Location:</strong> {profile['personal_info']['location']}<br>
        <strong>Email:</strong> {profile['personal_info']['email']}<br>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("###Links")
        st.markdown(f"[LinkedIn]({profile['personal_info']['linkedin']})")
        st.markdown(f"[GitHub]({profile['personal_info']['github']})")
        
        st.markdown("---")
        
        st.markdown("###Sample Questions")
        sample_questions = [
            "What are Jaswanth's key skills?",
            "Tell me about his current role",
            "What projects has he worked on?",
            "What is his educational background?",
            "Does he have any certifications?",
            "What ML/AI experience does he have?"
        ]
        
        for question in sample_questions:
            if st.button(question, key=question, use_container_width=True):
                st.session_state.clicked_question = question
        
        st.markdown("---")
        
        if st.button("Clear Chat", use_container_width=True):
            st.session_state.chatbot.reset_conversation()
            st.session_state.messages = []
            st.rerun()
    
    st.markdown("---")
    st.markdown("###About")
    st.markdown("This chatbot provides accurate information about the candidate's resume using AI. All responses are based strictly on the profile data.")

# Main chat interface
if not st.session_state.get("initialized"):
    st.error("Failed to initialize chatbot. Please check your configuration.")
    if not os.getenv("GROQ_API_KEY"):
        st.warning("GROQ_API_KEY not found! Please set it in your .env file.")
        st.code("GROQ_API_KEY=your-api-key-here")
        st.info("Get your free API key at: https://console.groq.com")
    st.stop()

# Display chat messages
chat_container = st.container()
with chat_container:
    for message in st.session_state.messages:
        role = message["role"]
        content = message["content"]
        
        if role == "user":
            st.markdown(f"""
            <div class="chat-message user-message">
                <strong>HR:</strong><br>
                {content}
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="chat-message assistant-message">
                <strong>Assistant:</strong><br>
                {content}
            </div>
            """, unsafe_allow_html=True)

# Handle clicked sample question
if "clicked_question" in st.session_state:
    user_input = st.session_state.clicked_question
    del st.session_state.clicked_question
    
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    # Get bot response
    with st.spinner("Thinking..."):
        try:
            response = st.session_state.chatbot.chat(user_input)
            st.session_state.messages.append({"role": "assistant", "content": response})
        except Exception as e:
            st.error(f"Error: {str(e)}")
    
    st.rerun()

# Chat input
user_input = st.chat_input("Ask about skills, experience, projects, education...")

if user_input:
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    # Get bot response
    with st.spinner("Thinking..."):
        try:
            response = st.session_state.chatbot.chat(user_input)
            st.session_state.messages.append({"role": "assistant", "content": response})
        except Exception as e:
            st.error(f"Error: {str(e)}")
    
    st.rerun()

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; font-size: 0.9rem;">
    Built with Streamlit | Powered by Groq (LLaMA-3.3-70B) | System-Prompt Driven
</div>
""", unsafe_allow_html=True)
