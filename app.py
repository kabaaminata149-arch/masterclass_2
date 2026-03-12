import gradio as gr
from transformers import pipeline

generator = pipeline("text-generation", model="distilgpt2")

def resumer(texte):
    prompt = "Fais un résumé court de ce texte : " + texte
    resultat = generator(prompt, max_length=80)
    return resultat[0]["generated_text"]

demo = gr.Interface(
    fn=resumer,
    inputs=gr.Textbox(lines=6, placeholder="Entrez votre texte..."),
    outputs="text",
    title="Résumé automatique de texte avec IA"
)

demo.launch()