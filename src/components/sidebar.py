import streamlit as st
import os
import requests

#--------------------------------#
#      Ollama Integration        #
#--------------------------------#
def get_ollama_models():
    """Get list of available Ollama models from local instance.
    
    Returns:
        list: Names of available Ollama models, or empty list if Ollama is not running
    """
    try:
        response = requests.get("http://localhost:11434/api/tags")
        if response.status_code == 200:
            models = response.json()
            return [model["name"] for model in models["models"]]
        return []
    except:
        return []

#--------------------------------#
#      Sidebar Configuration     #
#--------------------------------#
def render_sidebar():
    """Render the sidebar and handle API key & model configuration.
    
    Returns:
        dict: Contains selected provider and model information
    """
    with st.sidebar:
        st.markdown("### ⚙️ Configuration")
        st.write("")
        with st.expander("🤖 Model Selection", expanded=True):
            st.info("Using GROQ with Llama 3.3 70B Versatile")
            provider = "GROQ"
            model = "llama-3.3-70b-versatile"
        
        with st.expander("🔑 API Keys", expanded=True):
            st.info("API keys are stored temporarily in memory and cleared when you close the browser.")
            groq_api_key = st.text_input(
                "GROQ API Key",
                value=os.getenv("GROQ_API_KEY", ""),
                type="password",
                help="Enter your GROQ API key"
            )
            if groq_api_key:
                os.environ["GROQ_API_KEY"] = groq_api_key
            
            exa_api_key = st.text_input(
                "EXA API Key",
                type="password",
                placeholder="Enter your EXA API key",
                help="Enter your EXA API key for web search capabilities"
            )
            if exa_api_key:
                os.environ["EXA_API_KEY"] = exa_api_key

        st.write("")
        with st.expander("ℹ️ About", expanded=False):
            st.markdown("""
                This research assistant uses GROQ's Llama 3.3 70B Versatile model to help you:
                - Research any topic in depth
                - Analyze and summarize information
                - Provide structured reports with web search capabilities
                
                Enter your API keys to get started.
            """)
    return {
        "provider": provider,
        "model": model
    }