import streamlit as st
from textblob import TextBlob
import pandas as pd

# Page Configuration
st.set_page_config(page_title="Smart Doc Insights", page_icon="📄")

def analyze_text(text):
    blob = TextBlob(text)
    sentiment = blob.sentiment.polarity
    
    # Determine sentiment label
    if sentiment > 0.1:
        category = "Positive 😊"
    elif sentiment < -0.1:
        category = "Negative 😡"
    else:
        category = "Neutral 😐"
        
    return sentiment, category, blob.words

# --- UI Layout ---
st.title("📄 Smart Document Analyzer")
st.markdown("Upload a text file to extract insights automatically.")

uploaded_file = st.file_uploader("Choose a .txt file", type="txt")

if uploaded_file is not None:
    # Read the file
    content = uploaded_file.read().decode("utf-8")
    
    # Layout Columns
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Original Text")
        st.info(content[:500] + ("..." if len(content) > 500 else ""))

    # Perform Analysis
    score, label, words = analyze_text(content)

    with col2:
        st.subheader("AI Analysis")
        st.metric("Sentiment Score", f"{score:.2f}")
        st.write(f"Tone: **{label}**")
        st.write(f"Word Count: **{len(words)}**")

    # Word Frequency Table
    st.divider()
    st.subheader("Key Vocabulary")
    word_freq = pd.Series(words).value_counts().head(10)
    st.bar_chart(word_freq)

else:
    st.info("Waiting for a file to be uploaded...")

# Footer
st.sidebar.title("About")
st.sidebar.info("This app uses Python, Streamlit, and TextBlob to process natural language in real-time.")