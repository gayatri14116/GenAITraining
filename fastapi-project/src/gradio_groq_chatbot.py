import gradio as gr
from src.groq_client import GroqClient

# Initialize Groq client
groq_client = GroqClient()

def chat_with_groq(message, history):
    # Combine history into a list of messages for Groq
    messages = []
    for user, bot in history:
        if user and isinstance(user, str) and user.strip():
            messages.append({"role": "user", "content": user.strip()})
        if bot and isinstance(bot, str) and bot.strip():
            messages.append({"role": "assistant", "content": bot.strip()})
    if message and isinstance(message, str) and message.strip():
        messages.append({"role": "user", "content": message.strip()})
    # Call Groq API
    try:
        result = groq_client.chat(messages)
        # Format the response for display
        answer = result.get("answer", {})
        summary = answer.get("summary", "")
        intent = answer.get("intent", "")
        priority = answer.get("priority", "")
        confidence = result.get("confidence_score", "")
        actions = result.get("suggested_actions", [])
        raw = result.get("raw_response", "")
        #display = f"Summary: {summary}\nIntent: {intent}\nPriority: {priority}\nConfidence: {confidence}\nSuggested Actions: {', '.join(actions)}\n---\nLLM Response: {raw}"
        #display= f"actions: {', '.join(actions)}\n---\nLLM Response: {raw}"
        display= f"{', '.join(actions)}"
    except Exception as e:
        display = f"Error: {str(e)}"
    return display

with gr.Blocks() as demo:
    gr.ChatInterface(
        fn=chat_with_groq,
        title="Groq Chatbot",
        description="Chat with Groq LLM via API.",
    )

demo.launch()
