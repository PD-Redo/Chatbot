import gradio as gr
from transformers import pipeline

# Load AI model
generator = pipeline(
    "text-generation",
    model="distilgpt2"
)

def autocomplete(text):
    if not text.strip():
        return ""

    result = generator(
        text,
        max_new_tokens=20,
        temperature=0.7,
        pad_token_id=50256
    )

    generated = result[0]["generated_text"]

    suggestion = generated[len(text):]
//comment
    return suggestion.strip()

app = gr.Interface(
    fn=autocomplete,
    inputs=gr.Textbox(
        lines=4,
        placeholder="Type something..."
    ),
    outputs="text",
    title="Universal AI Autocomplete",
    description="AI-powered sentence completion"
)

app.launch()