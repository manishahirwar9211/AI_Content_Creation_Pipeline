import os
from typing import TypedDict
class pipelinestate(TypedDict):
    raw_input : str
    edited_text : str
    script_text : str
    final_output : str

from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
llm = ChatGroq(model = "openai/gpt-oss-20b", temperature = 0.7)

def editor_node(state : pipelinestate) -> dict:
    """ Stage 1. Cleans up grammar, remove typos and refines the tone."""
    prompt = (
        "You are an expert copyeditor. Clean up the following raw text."
        "Fix any grammatical error, spelling mistakes, and smoot out the transition flow"
        "while keeping the core message intact. Return only the editor text.\n\n"
        f"Text:\n{state['raw_input']}"
    )
    responce = llm.invoke(prompt)
    return {'edited_text': responce.content.strip()}

def scriptwriter_node(state : pipelinestate) -> dict:
    """ Stage 2. Formats the clean text into an engaging video script style."""
    print("\n ---[stage 2. Executing the scriptwrite node...]")
    prompt = (
        "You are a charismatic YouTube content creator. Take this edited text and transform into a funny way"
        "It into a highly engaging, punchy, conversational video script"
        "Like a real speaking passionately, return only the script conternt...\n\n"
        f"Edited Text:\n{state['edited_text']}"
    )
    responce = llm.invoke(prompt)
    return {'script_text': responce.content.strip()}

def tranlator_node(state : pipelinestate) -> dict:
    """ Stage 3. Translates the script into natural flowing Hinglish."""
    print("\n ---[stage 3. Executing Hinglihs translator node...]")
    prompt = (
        "You are an expert content localizer for the Indian Market."
        "Take the following script and convert it into natural, flowing 'Hinglish'"
        "Return only the final Hinglish text...\n\n"
        f"Script:\n{state['script_text']}"
    )
    responce = llm.invoke(prompt)
    return {'final_output': responce.content.strip()}

from langgraph.graph import StateGraph, START, END
# creater the graph
graph = StateGraph(pipelinestate)

# add the nodes in out graph
graph.add_node('editor', editor_node)
graph.add_node('script', scriptwriter_node)
graph.add_node('translator', tranlator_node)

# add adges seqential ( one after another )
graph.add_edge(START,'editor')
graph.add_edge('editor','script')
graph.add_edge('script','translator')
graph.add_edge('translator', END)

# compile the graph
app = graph.compile()
result = app.invoke({
    'raw_input':"AI agents are the future of tech."})

print('\n\n Your result ------------')
print(result['final_output'])






