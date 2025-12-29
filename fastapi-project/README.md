c = get_default_sync_client()
# FastAPI Groq Assignment

This project demonstrates the use of the Groq API with a FastAPI backend. It is designed to interact with large language models (LLMs) via Groq, providing endpoints for chat and inference, and includes a Gradio-based chatbot UI.

## Features
- FastAPI backend for serving LLM requests
- Integration with Groq API (not OpenAI)
- Modular client structure for Groq
- Gradio UI for interactive chatbot experience
- Metrics and reporting modules
- Example prompts and test cases

## Project Structure
```
fastapi-project/
├── groq_config.py           # Groq API configuration
├── pyproject.toml           # Project metadata and dependencies
├── requirements.txt         # Python dependencies
├── venv_probe.py            # Virtual environment probe
├── metrics/                 # Metrics collection
├── prompts/
│   └── prompt.py            # Example prompts
├── reports/                 # Reporting utilities
├── src/
│   ├── app.py               # FastAPI app entry point
│   ├── gradio_groq_chatbot.py # Gradio chatbot UI
│   ├── groq_client.py       # Groq API client
│   ├── groq_main.py         # Main Groq logic
│   ├── llm_client.py        # LLM client abstraction
│   ├── main.py              # Main server runner
│   └── openai_client.py     # (Not used in Groq assignment)
├── test/
│   ├── test_llm_client.py   # LLM client tests
│   └── test_main.py         # Main app tests
```

## Setup
1. **Clone the repository**
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Configure Groq API**:
   - Set your Groq API key in `groq_config.py` or as an environment variable.
4. **Run the FastAPI server**:
   ```bash
   uvicorn src.app:app --reload
   ```
5. **Access the Gradio chatbot**:
   - Run `src/gradio_groq_chatbot.py` or follow instructions in the file.

## Notes
- This project is focused on Groq integration. The OpenAI client is present for reference but not used in this assignment.
- For custom prompts, edit `prompts/prompt.py`.
- For metrics and reports, see the respective folders.

## Testing
Run tests using:
```bash
pytest test/
```

## License
MIT License
finally:
	c.close()
```

.\.venv\Scripts\python -m uvicorn src.app:app --reload --app-dir .
