# LangGraph Smart Assistant

This project implements a multi-path AI assistant using a LangGraph State Graph. It automatically routes the user's queries to either a calculator tool or a general chat model depending on the input.

## System Architecture

```mermaid
graph TD
    START([Start]) --> Router{Router Edge}
    Router -- contains operators +, -, *, /, % --> Calculator[Calculator Node]
    Router -- other text --> Chat[Chat Node]
    Calculator --> END([End])
    Chat --> END([End])
```

- **Router**: Evaluates whether the question contains mathematical operators (`+`, `-`, `*`, `/`, `%`) and routes to the **Calculator** node if true; otherwise, routes to the **Chat** node.
- **Calculator Node**: Dynamically computes simple mathematical expressions.
- **Chat Node**: Invokes the Groq LLM (`llama-3.3-70b-versatile`) to answer general text questions.
- **State**: The graph passes the `AgentState` consisting of `question` and `answer`.

---

## Setup Instructions

### 1. Prerequisites
- Python 3.8 or higher.
- A Groq API key (from [Groq Console](https://console.groq.com/)).

### 2. Activate the Virtual Environment
Activate the existing virtual environment:
- **Windows (PowerShell)**:
  ```powershell
  .\venvy\Scripts\Activate.ps1
  ```
- **Windows (Command Prompt)**:
  ```cmd
  .\venvy\Scripts\activate.bat
  ```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Environment Variables
Create a `.env` file in the root directory:
```env
GROQ_API_KEY=your_groq_api_key_here
```

---

## How to Run

Run the script to start the CLI-based smart assistant:
```bash
python app.py
```
Type `exit` to close the program.

---

## Security Note ⚠️
The Calculator Node uses Python's built-in `eval()` function to compute mathematical results. While this is sufficient for a local toy demonstration, **never use `eval()` on raw user input in production applications**, as it allows arbitrary code execution (ACE) vulnerabilities. For production use cases, replace `eval()` with a safe math expression parser like `sympy` or a dedicated library like `simpleeval`.
