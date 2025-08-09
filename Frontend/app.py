import streamlit as st
import requests
import time
from typing import Optional

# Page configuration
st.set_page_config(
    page_title="LLaMA Text Summarizer",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Constants
BACKEND_URL = "http://localhost:8000"

def check_backend_health():
    """Check if the FastAPI backend is running"""
    try:
        response = requests.get(f"{BACKEND_URL}/health", timeout=5)
        return response.status_code == 200, response.json()
    except:
        return False, None

def get_available_models():
    """Get available models from the backend"""
    try:
        response = requests.get(f"{BACKEND_URL}/models/", timeout=5)
        if response.status_code == 200:
            return response.json().get("models", ["llama2"])
        return ["llama2"]
    except:
        return ["llama2"]

def summarize_text(text: str, model: str, max_length: int):
    """Send text to backend for summarization"""
    try:
        response = requests.post(
            f"{BACKEND_URL}/summarize/",
            data={
                "text": text,
                "model": model,
                "max_length": max_length
            },
            timeout=120
        )
        
        if response.status_code == 200:
            return True, response.json()
        else:
            error_detail = response.json().get("detail", "Unknown error")
            return False, {"error": error_detail}
    except requests.exceptions.Timeout:
        return False, {"error": "Request timeout - the text might be too long"}
    except requests.exceptions.ConnectionError:
        return False, {"error": "Cannot connect to backend. Make sure FastAPI server is running."}
    except Exception as e:
        return False, {"error": str(e)}

# Main app
def main():
    st.title("🦙 LLaMA Text Summarizer")
    st.markdown("*Powered by LLaMA via Ollama, FastAPI, and Streamlit*")
    
    # Sidebar for settings
    with st.sidebar:
        st.header("⚙️ Settings")
        
        # Check backend health
        is_healthy, health_info = check_backend_health()
        if is_healthy:
            st.success("✅ Backend Connected")
            if health_info and health_info.get("ollama") == "connected":
                st.success("✅ Ollama Connected")
            else:
                st.warning("⚠️ Ollama Disconnected")
        else:
            st.error("❌ Backend Disconnected")
            st.error("Make sure FastAPI server is running on localhost:8000")
        
        st.divider()
        
        # Model selection
        available_models = get_available_models()
        selected_model = st.selectbox(
            "Select Model",
            available_models,
            index=0,
            help="Choose the LLaMA model for summarization"
        )
        
        # Summary length
        max_length = st.slider(
            "Summary Length (words)",
            min_value=50,
            max_value=500,
            value=150,
            step=25,
            help="Approximate number of words in the summary"
        )
        
        st.divider()
        
        # Instructions
        st.markdown("""
        ### 📋 Instructions
        1. Enter your text in the main area
        2. Adjust settings if needed
        3. Click 'Summarize Text'
        4. Wait for the AI to process
        
        ### 💡 Tips
        - Longer texts work better
        - Minimum 50 characters required
        - Processing may take 30-60 seconds
        """)
    
    # Main content area
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.header("📝 Input Text")
        user_input = st.text_area(
            "Enter your text here:",
            height=400,
            placeholder="Paste or type the text you want to summarize...",
            help="Enter at least 50 characters for summarization"
        )
        
        # Character count
        char_count = len(user_input)
        if char_count < 50:
            st.warning(f"Text too short: {char_count}/50 characters minimum")
        else:
            st.info(f"Character count: {char_count}")
        
        # Summarize button
        summarize_button = st.button(
            "🚀 Summarize Text",
            type="primary",
            disabled=char_count < 50 or not is_healthy,
            use_container_width=True
        )
    
    with col2:
        st.header("📄 Summary")
        
        if summarize_button and user_input.strip():
            with st.spinner("🤖 AI is analyzing your text..."):
                # Progress bar
                progress_bar = st.progress(0)
                for i in range(100):
                    time.sleep(0.01)
                    progress_bar.progress(i + 1)
                
                success, result = summarize_text(user_input, selected_model, max_length)
                
                if success:
                    st.success("✅ Summary generated successfully!")
                    
                    # Display summary
                    st.markdown("### Summary:")
                    st.write(result["summary"])
                    
                    # Display statistics
                    col_stats1, col_stats2, col_stats3 = st.columns(3)
                    with col_stats1:
                        st.metric("Original Length", f"{result['original_length']} chars")
                    with col_stats2:
                        st.metric("Summary Length", f"{result['summary_length']} chars")
                    with col_stats3:
                        compression_ratio = round((1 - result['summary_length'] / result['original_length']) * 100, 1)
                        st.metric("Compression", f"{compression_ratio}%")
                    
                    # Model info
                    st.info(f"Model used: {result['model_used']}")
                    
                    # Download button
                    st.download_button(
                        label="📥 Download Summary",
                        data=result["summary"],
                        file_name="summary.txt",
                        mime="text/plain"
                    )
                    
                else:
                    st.error(f"❌ Error: {result.get('error', 'Unknown error')}")
        
        elif not user_input.strip():
            st.info("👆 Enter some text in the left panel to get started!")
        
        else:
            st.info("📝 Your summary will appear here...")

    # Footer
    st.divider()
    st.markdown("""
    <div style='text-align: center; color: #666;'>
        <p>Built with ❤️ using LLaMA, Ollama, FastAPI, and Streamlit</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
