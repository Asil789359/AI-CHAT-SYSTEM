import streamlit as st
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
import os
import json
from datetime import datetime

# Configuration
MODEL_NAME = "microsoft/Phi-3-mini-4k-instruct"  # Small model for offline use
MAX_NEW_TOKENS = 512
TEMPERATURE = 0.7
TOP_P = 0.9

# Memory optimization
bnb_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype=torch.float16,
    bnb_4bit_use_double_quant=True,
)

@st.cache_resource
def load_model():
    """Load the quantized model and tokenizer."""
    try:
        tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
        model = AutoModelForCausalLM.from_pretrained(
            MODEL_NAME,
            quantization_config=bnb_config,
            device_map="auto",
            trust_remote_code=True
        )
        return tokenizer, model
    except Exception as e:
        st.error(f"Failed to load model: {e}")
        return None, None

def generate_response(tokenizer, model, prompt, history):
    """Generate response using the model."""
    # Create conversation context
    messages = []
    for msg in history[-5:]:  # Keep last 5 messages for context
        messages.append({"role": "user", "content": msg["user"]})
        messages.append({"role": "assistant", "content": msg["assistant"]})
    messages.append({"role": "user", "content": prompt})

    # Format for Phi-3
    formatted_prompt = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)

    inputs = tokenizer(formatted_prompt, return_tensors="pt").to(model.device)

    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=MAX_NEW_TOKENS,
            temperature=TEMPERATURE,
            top_p=TOP_P,
            do_sample=True,
            pad_token_id=tokenizer.eos_token_id
        )

    response = tokenizer.decode(outputs[0][inputs['input_ids'].shape[1]:], skip_special_tokens=True)
    return response.strip()

def save_conversation(history, filename="conversation.json"):
    """Save conversation to local file."""
    with open(filename, "w") as f:
        json.dump(history, f, indent=2)

def load_conversation(filename="conversation.json"):
    """Load conversation from local file."""
    if os.path.exists(filename):
        with open(filename, "r") as f:
            return json.load(f)
    return []

def main():
    st.set_page_config(
        page_title="Offline AI Chatbot",
        page_icon="🤖",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    st.title("🤖 Offline AI Chatbot")
    st.markdown("*100% Private, No Internet Required*")

    # Sidebar
    with st.sidebar:
        st.header("Settings")
        if st.button("New Conversation"):
            st.session_state.history = []
            st.rerun()

        st.header("Model Info")
        st.write(f"Model: {MODEL_NAME}")
        st.write("Quantization: 4-bit")
        st.write("Status: Offline Ready")

        if st.button("Save Conversation"):
            save_conversation(st.session_state.history)
            st.success("Conversation saved locally!")

        if st.button("Load Conversation"):
            st.session_state.history = load_conversation()
            st.success("Conversation loaded!")

    # Load model
    with st.spinner("Loading model... (this may take a moment)"):
        tokenizer, model = load_model()

    if tokenizer is None or model is None:
        st.error("Failed to load the AI model. Please check your internet connection for initial download.")
        return

    # Initialize session state
    if "history" not in st.session_state:
        st.session_state.history = []

    # Chat interface
    chat_container = st.container()

    with chat_container:
        for msg in st.session_state.history:
            with st.chat_message("user"):
                st.write(msg["user"])
            with st.chat_message("assistant"):
                st.write(msg["assistant"])

    # Input
    if prompt := st.chat_input("Type your message..."):
        # Add user message
        st.session_state.history.append({"user": prompt, "assistant": ""})

        with st.chat_message("user"):
            st.write(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = generate_response(tokenizer, model, prompt, st.session_state.history[:-1])

        # Update history
        st.session_state.history[-1]["assistant"] = response

        # Display response
        with st.chat_message("assistant"):
            st.write(response)

        # Auto-save
        save_conversation(st.session_state.history)

if __name__ == "__main__":
    main()
