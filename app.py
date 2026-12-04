# app.py

import streamlit as st
from typing import TypedDict
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, START, END

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="AI Content Pipeline",
    page_icon="🎬",
    layout="wide"
)

# Initialize LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7
)

# Define pipeline state
class PipelineState(TypedDict):
    raw_input: str
    edited_text: str
    script_text: str
    final_output: str


# Stage 1: Editor Node
def editor_node(state: PipelineState) -> dict:
    prompt = (
        "You are an expert copyeditor. Clean up the following raw text. "
        "Fix grammatical errors, spelling mistakes, and improve flow "
        "while keeping the core message intact. Return only the edited text.\n\n"
        f"Text:\n{state['raw_input']}"
    )

    response = llm.invoke(prompt)
    return {"edited_text": response.content.strip()}


# Stage 2: Scriptwriter Node
def scriptwriter_node(state: PipelineState) -> dict:
    prompt = (
        "You are a charismatic YouTube content creator. "
        "Transform the following edited text into a funny, engaging, "
        "punchy, conversational video script. "
        "Make it sound natural and energetic. Return only the script.\n\n"
        f"Edited Text:\n{state['edited_text']}"
    )

    response = llm.invoke(prompt)
    return {"script_text": response.content.strip()}


# Stage 3: Translator Node
def translator_node(state: PipelineState) -> dict:
    prompt = (
        "You are an expert content localizer for the Indian audience. "
        "Convert the following script into natural, flowing Hinglish. "
        "Use a conversational mix of Hindi and English. "
        "Return only the final Hinglish text.\n\n"
        f"Script:\n{state['script_text']}"
    )

    response = llm.invoke(prompt)
    return {"final_output": response.content.strip()}


# Build LangGraph
graph = StateGraph(PipelineState)

graph.add_node("editor", editor_node)
graph.add_node("script", scriptwriter_node)
graph.add_node("translator", translator_node)

# Sequential workflow
graph.add_edge(START, "editor")
graph.add_edge("editor", "script")
graph.add_edge("script", "translator")
graph.add_edge("translator", END)

# Compile graph
app = graph.compile()


# Streamlit UI
st.title("🎬 AI Content Creation Pipeline")
st.caption("Transform raw text into an engaging Hinglish video script using LangGraph.")

st.divider()

raw_text = st.text_area(
    "Enter your raw text",
    placeholder="Example: AI agents are the future of technology...",
    height=180
)

if st.button("Generate Content 🚀", type="primary", use_container_width=True):

    if not raw_text.strip():
        st.warning("Please enter some text first.")

    else:
        initial_state = {
            "raw_input": raw_text,
            "edited_text": "",
            "script_text": "",
            "final_output": ""
        }

        try:
            with st.spinner("Running AI pipeline... Please wait."):

                result = app.invoke(initial_state)

            st.success("Content generated successfully!")

            st.subheader("📝 Stage 1: Edited Text")
            st.write(result["edited_text"])

            st.divider()

            st.subheader("🎤 Stage 2: YouTube Video Script")
            st.write(result["script_text"])

            st.divider()

            st.subheader("🇮🇳 Stage 3: Final Hinglish Output")
            st.write(result["final_output"])

        except Exception as e:
            st.error(f"Something went wrong: {e}")




