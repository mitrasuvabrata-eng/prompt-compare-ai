import streamlit as st
import requests
import json
from datetime import datetime

st.set_page_config(page_title="PromptCompare AI", page_icon="🖼️", layout="wide")

st.title("PromptCompare AI")
st.markdown("Compare and evaluate different AI image generation prompts with AI-powered analysis.")

# ====================== SALAD LLM FUNCTION ======================
def call_salad_llm(prompt: str) -> str:
    salad_url = "https://honeyberry-shallot-xnmpp33ylboezrtr.salad.cloud"
    salad_api_key = "salad_cloud_user_tKQofHMn2eFsp1ICOHCFrr0TgUY8DhzVwWQMre7TxQ40uGpTQ"
    
    payload = {
        "model": "llama3.2",
        "messages": [{"role": "user", "content": prompt}],
        "stream": False
    }
    headers = {
        "Content-Type": "application/json",
        "Salad-Api-Key": salad_api_key
    }
    
    try:
        response = requests.post(f"{salad_url}/api/chat", json=payload, headers=headers, timeout=120)
        response.raise_for_status()
        return response.json()["message"]["content"]
    except Exception as e:
        return f"Error: {str(e)}"

# ====================== MAIN UI ======================
col1, col2 = st.columns(2)

with col1:
    st.subheader("Prompt A")
    prompt_a = st.text_area("Enter Prompt A", 
                           value="A cyberpunk city at night, neon lights, rainy street, highly detailed",
                           height=100)

with col2:
    st.subheader("Prompt B")
    prompt_b = st.text_area("Enter Prompt B", 
                           value="A futuristic city at night with flying cars and neon signs",
                           height=100)

if st.button("Compare Prompts with AI Analysis", type="primary", use_container_width=True):
    
    if not prompt_a or not prompt_b:
        st.warning("Please enter both prompts.")
    else:
        with st.spinner("Analyzing prompts using Salad LLM..."):
            
            analysis_prompt = f"""
            You are an expert in AI image prompt engineering.

            Compare these two prompts for AI image generation:

            Prompt A: {prompt_a}
            Prompt B: {prompt_b}

            Please provide a clear analysis in this format:

            1. Which prompt is better overall and why?
            2. Strengths of Prompt A
            3. Strengths of Prompt B
            4. Suggested improved version of the weaker prompt
            """

            result = call_salad_llm(analysis_prompt)

            st.markdown("---")
            st.subheader("AI Analysis Result")

            st.markdown(result)

            # Placeholder images (we can improve this later)
            st.markdown("### Visual Comparison (Demo Images)")
            col_img1, col_img2 = st.columns(2)
            
            with col_img1:
                st.image("https://picsum.photos/id/1015/400/300", caption="Prompt A Result", use_container_width=True)
            with col_img2:
                st.image("https://picsum.photos/id/1016/400/300", caption="Prompt B Result", use_container_width=True)