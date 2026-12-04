# 🎬 AI-Powered Content Generation Pipeline using LangGraph

## 📌 Overview

The AI-Powered Content Generation Pipeline is a multi-stage application built using **Python, LangChain, LangGraph, and Groq LLMs**.

The application transforms raw user text into an engaging video script and converts it into natural Hinglish through a sequential AI workflow.

It uses multiple specialized nodes connected through LangGraph, with shared state management to pass information between different stages.

## 🚀 Features

- **Text Editing:** Corrects grammar, spelling mistakes, and improves sentence flow.
- **Script Generation:** Converts edited text into an engaging, conversational YouTube-style video script.
- **Hinglish Translation:** Translates the generated script into natural Hinglish.
- **State Management:** Uses TypedDict to define and manage shared workflow state.
- **Sequential Workflow:** Connects multiple AI nodes using LangGraph.
- **Interactive UI:** Provides a simple interface using Streamlit.
- **LLM Integration:** Uses Groq API with the GPT-OSS-20B model.

## 🛠️ Tech Stack

- **Programming Language:** Python
- **LLM Framework:** LangChain
- **Workflow Orchestration:** LangGraph
- **LLM Provider:** Groq
- **Model:** GPT-OSS-20B
- **Frontend:** Streamlit
- **Environment Management:** Python-dotenv

## 🏗️ Workflow Architecture

The application follows a sequential workflow with three specialized nodes.

```text
             User Input
                 |
                 v
          +--------------+
          |  Editor Node |
          +--------------+
                 |
                 v
       +-------------------+
       | Scriptwriter Node |
       +-------------------+
                 |
                 v
        +-----------------+
        | Translator Node |
        +-----------------+
                 |
                 v
         Final Hinglish
             Output
```

### 1. Editor Node

- Receives raw user input.
- Corrects grammatical and spelling errors.
- Improves sentence structure and readability.
- Preserves the original meaning.

### 2. Scriptwriter Node

- Receives the edited text.
- Converts it into an engaging YouTube-style script.
- Adds a conversational and energetic tone.
- Makes the content more interesting for viewers.

### 3. Translator Node

- Receives the generated video script.
- Converts the content into natural Hinglish.
- Maintains the original message and conversational flow.

## 🧠 State Management

The project uses Python's `TypedDict` to define the structure of the shared pipeline state.

```python
from typing import TypedDict

class PipelineState(TypedDict):
    raw_input: str
    edited_text: str
    script_text: str
    final_output: str
```

Each node reads the required information from the state and returns updates that are used by subsequent nodes.

## 🎯 Example

**Input:**

```text
AI agents are the future of technology.
```

**Pipeline Processing:**

1. Editor Node → Improves the original sentence.
2. Scriptwriter Node → Creates an engaging video script.
3. Translator Node → Converts the script into natural Hinglish.

**Output:**

The application generates a conversational Hinglish script ready for further editing and content creation.

*Note: The exact generated output depends on the LLM response.*

## 📚 Key Concepts Learned

Through this project, I explored:

- LangGraph StateGraph
- State Declaration using TypedDict
- Nodes and Edges
- START and END
- Sequential Workflow Execution
- Shared State Management
- LangChain Chat Models
- Groq API Integration
- Streamlit Application Development

## 🔮 Future Improvements

- Add multiple language options.
- Add tone and script-length selection.
- Implement conditional routing.
- Add human-in-the-loop approval.
- Provide downloadable text output.
- Add conversation history and workflow visualization.

## 👨‍💻 Author

**Manish Ahirwar**

B.Tech – Electrical & Electronics Engineering

Interested in Data Analytics, Machine Learning, Generative AI, and Agentic AI.
⭐ If you find this project interesting, consider giving the repository a star!
