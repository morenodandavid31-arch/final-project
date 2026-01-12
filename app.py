"""
Streamlit UI for Addiction Data Chatbot
Provides a friendly, minimal interface for querying addiction population data
"""

import streamlit as st
import pandas as pd
from chatbot import AddictionChatbot
import os
from dotenv import load_dotenv

load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Addiction Data Chatbot",
    page_icon="🤝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for enhanced, modern design
st.markdown("""
<style>
    :root {
        --primary: #667eea;
        --primary-light: #764ba2;
        --secondary: #f093fb;
        --dark: #1a202c;
        --light: #f7fafc;
    }

    * {
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }

    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        min-height: 100vh;
    }

    /* Chat Messages */
    .stChatMessage {
        background-color: white;
        border-radius: 15px;
        padding: 1.2rem;
        margin-bottom: 1.2rem;
        box-shadow: 0 4px 15px rgba(0,0,0,0.08);
        border: 1px solid #e2e8f0;
        animation: slideIn 0.3s ease-out;
    }

    @keyframes slideIn {
        from {
            opacity: 0;
            transform: translateY(10px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    .user-message {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        margin-left: 20px;
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
    }

    .user-message b {
        font-size: 0.95rem;
        opacity: 0.95;
    }

    .assistant-message {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        color: #1a202c;
        margin-right: 20px;
        border-left: 4px solid #667eea;
    }

    .assistant-message b {
        color: #667eea;
        font-size: 0.95rem;
    }

    /* Headers */
    h1 {
        color: #2d3748;
        margin-bottom: 0.5rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 700;
        font-size: 2.5rem;
    }

    h2 {
        color: #4a5568;
        font-weight: 600;
        margin-top: 1.5rem;
    }

    h3 {
        color: #2d3748;
        font-weight: 600;
    }

    /* Buttons */
    .stButton > button {
        border-radius: 10px;
        padding: 0.6rem 1.2rem;
        font-weight: 600;
        transition: all 0.3s ease;
        border: none;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
    }

    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: white !important;
    }

    .stButton > button[kind="secondary"] {
        background-color: #f0f0f0 !important;
        color: #2d3748 !important;
    }

    /* Input */
    .stTextInput > div > div > input {
        border-radius: 10px;
        border: 2px solid #e2e8f0;
        padding: 0.8rem;
        font-size: 1rem;
        transition: all 0.3s ease;
    }

    .stTextInput > div > div > input:focus {
        border-color: #667eea !important;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1) !important;
    }

    /* Sidebar */
    .stSidebar {
        background: linear-gradient(180deg, #ffffff 0%, #f7fafc 100%);
        border-right: 1px solid #e2e8f0;
    }

    .stSidebar [data-testid="stSidebarContent"] {
        background: transparent;
    }

    /* Metrics */
    .stMetric {
        background-color: white;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
        transition: all 0.3s ease;
    }

    .stMetric:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.2);
    }

    /* Expander */
    .stExpander {
        border: 1px solid #e2e8f0;
        border-radius: 10px;
        background-color: white;
    }

    .stExpander > div > div > button {
        background-color: #f7fafc;
        border-radius: 8px;
    }

    /* Alert/Warning */
    .stAlert {
        border-radius: 10px;
        padding: 1rem;
    }

    /* Data Frame */
    .stDataFrame {
        border-radius: 10px;
        overflow: hidden;
    }

    /* Divider */
    hr {
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, #667eea, transparent);
        margin: 2rem 0;
    }

    /* Spinner */
    .stSpinner {
        color: #667eea;
    }

    /* Text */
    .stCaption {
        color: #718096;
        font-size: 0.85rem;
    }

    /* Success/Error Messages */
    .stSuccess {
        background-color: #f0fff4 !important;
        border-left: 4px solid #48bb78 !important;
        border-radius: 8px !important;
    }

    .stWarning {
        background-color: #fffaf0 !important;
        border-left: 4px solid #ed8936 !important;
        border-radius: 8px !important;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'chatbot' not in st.session_state:
    csv_path = os.path.join(os.path.dirname(__file__), "addiction_population_data.csv")
    api_key = os.getenv("GOOGLE_API_KEY")
    st.session_state.chatbot = AddictionChatbot(csv_path, api_key)

if 'messages' not in st.session_state:
    st.session_state.messages = []

# Sidebar with enhanced design
with st.sidebar:
    st.markdown("### ⚙️ Configuration")

    if not os.getenv("GOOGLE_API_KEY"):
        st.warning("⚠️ No API key found. Please add GOOGLE_API_KEY to your .env file.")
    else:
        st.success("✅ API key configured")

    st.markdown("---")
    st.markdown("### 📊 Dataset Overview")

    stats = st.session_state.chatbot.get_statistics()

    # Display key statistics
    st.metric("📈 Total Records", f"{stats['total_records']:,}")

    col1, col2 = st.columns(2)
    with col1:
        st.metric("👤 Avg Age", f"{stats['average_age']:.1f} yrs")
        st.metric("🏃 Avg BMI", f"{stats['average_bmi']:.1f}")
    with col2:
        st.metric("🚬 Daily Smokes", f"{stats['average_smokes_per_day']:.1f}")
        st.metric("🍷 Weekly Drinks", f"{stats['average_drinks_per_week']:.1f}")

    st.markdown("---")
    st.markdown("### 💡 Quick Questions")
    st.markdown("*Click any question below to get instant insights:*")

    quick_questions = [
        "What's the average age?",
        "Tell me about employment status",
        "Mental health statistics",
        "Smoking vs drinking patterns",
        "Social support analysis"
    ]

    for q in quick_questions:
        if st.button(q, key=q, use_container_width=True):
            st.session_state.messages.append({"role": "user", "content": q})
            # Generate response for quick question
            with st.spinner("🔍 Searching data and generating response..."):
                response, results, source = st.session_state.chatbot.process_question(q)
            st.session_state.messages.append({
                "role": "assistant",
                "content": response,
                "data": results,
                "source": source
            })
            st.rerun()

    st.markdown("---")
    st.markdown("### 🧹 Actions")
    if st.button("🔄 Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")
    st.markdown("""
    <div style='background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%);
                padding: 1rem; border-radius: 10px; margin-top: 1rem;'>
        <p style='font-size: 0.85rem; color: #2d3748; margin: 0;'>
            <b>💬 Tip:</b> Ask any question about addiction data or general topics.
            The AI will search the dataset and provide insights!
        </p>
    </div>
    """, unsafe_allow_html=True)

# Main content
st.markdown("# 🤖 Addiction Data Chatbot")

col1, col2 = st.columns([3, 1])
with col1:
    st.markdown("### Powered by AI & Your Data")
    st.markdown("*Ask questions about addiction and population data. I'll search our dataset and provide intelligent insights.*")
with col2:
    st.markdown("")
    st.markdown("")
    st.success("✨ Ready to Help!")

st.markdown("---")

# Display chat history with better styling
if st.session_state.messages:
    st.markdown("### 💬 Conversation")
    for message in st.session_state.messages:
        if message["role"] == "user":
            st.markdown(f"""
            <div class='stChatMessage user-message'>
                <b>👤 You:</b><br>{message["content"]}
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class='stChatMessage assistant-message'>
                <b>🤖 Assistant:</b><br>{message["content"]}
            </div>
            """, unsafe_allow_html=True)

            if "data" in message and message["data"] is not None:
                with st.expander("📋 View Data Sample"):
                    st.dataframe(message["data"].head(10), use_container_width=True)

            if "source" in message:
                st.caption(f"📌 Source: {message['source']}")
else:
    st.info("👋 Start by asking a question or clicking a quick question button!")

# Input area
st.markdown("---")
st.markdown("### ❓ Ask a Question")

col1, col2 = st.columns([0.85, 0.15])

with col1:
    user_input = st.text_input(
        "Your question:",
        placeholder="e.g., 'What is the average age?' or 'Show me smoking patterns...'",
        label_visibility="collapsed"
    )

with col2:
    send_button = st.button("Send", use_container_width=True, type="primary")

# Process input
if send_button and user_input:
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Generate response
    with st.spinner("🔍 Searching data and generating response..."):
        response, results, source = st.session_state.chatbot.process_question(user_input)

    # Add assistant message
    st.session_state.messages.append({
        "role": "assistant",
        "content": response,
        "data": results,
        "source": source
    })

    st.rerun()

# Footer with enhanced design
st.markdown("---")
st.markdown("""
<div style='text-align: center; padding: 2rem 0; color: #4a5568;'>
    <div style='background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%);
                padding: 1.5rem; border-radius: 15px; margin-bottom: 1rem;'>
        <p style='font-size: 0.95rem; margin: 0.5rem 0;'>🔐 <b>Secure & Private</b> - Your data is processed locally</p>
        <p style='font-size: 0.95rem; margin: 0.5rem 0;'>⚡ <b>Powered by Google Gemini AI</b> - Fast & Intelligent Responses</p>
        <p style='font-size: 0.95rem; margin: 0.5rem 0;'>📊 <b>Data-Driven Insights</b> - Using 3000+ Population Records</p>
    </div>
    <p style='font-size: 0.85rem; color: #718096; margin-top: 1rem;'>Built with ❤️ for addiction data analysis research</p>
    <p style='font-size: 0.8rem; color: #a0aec0;'>© 2026 David Chatbot • All Rights Reserved</p>
</div>
""", unsafe_allow_html=True)
