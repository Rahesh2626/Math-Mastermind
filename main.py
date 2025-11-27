import streamlit as st
from google import genai
from google.genai import types
import io
import config
client = genai.Client(api_key = config.GEMINI_API_KEY)
def generate_response(prompt: str, temperature: float = 0.1)->str:
    try:
        system_prompt = """You are a Math Mastermind An Expert Mathematics Problem Solver"""
        full_prompt = f"{system_prompt}\n math problem: {prompt}"
        contents = [types.Content (role = "user", parts = [types.Part.from_text(text = full_prompt)])]
        config_params = types.GenerateContentConfig(temperature = temperature)
        response = client.models.generate_content(model = "gemini-2.0-flash", contents = contents, config = config_params)
        return response.text
    except Exception as e:
        return f"Error : {str(e)}"
def setup_ui():
    st.set_page_config(page_title = "Math Mastermind", layout = "centered")
    st.title("Math Mastermind")
    st.write("Your Expert Mathematical Problem Solver, I can solve any mathematical problem ")
    with st.expander("?? Example problem I can solve"):
        st.markdown("""
example - What is the are of Cylinder
                 Ex - 4x + 5y = 10, 3x - y = 6""")
    if "history" not in st.session_state:
        st.session_state.history = []
    if "input_key" not in st.session_state:
        st.session_state.input_key = 0
    col_clear, col_export = st.column[1,2]
    with col_clear:
        if st.button("?? CLear Conversation"):
            st.session_state.history = []
            st.rerun()
    with col_export:
        if st.session_state.history:
            export_text = ""
            for idx, qa in enumerate(st.session_state.history, start = 1): 
                export_text += f"Q {idx}: {qa["question"]}\n"
                export_text += f"A {idx}: {qa["answer"]}\n"
            bio = io.BytesIO()
            bio.write(export_text.encode("utf-8"))
            bio.seek(0)
            st.download_button(
                label = "?? Export math solutions",
                data = bio,
                file_name = "math_mastermind.dxt",
                mime = "text/plain"
            )