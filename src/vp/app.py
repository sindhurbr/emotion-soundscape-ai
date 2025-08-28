import gradio as gr

def analyze(audio):
    if audio is None:
        return "No audio provided"
    return "Audio received!"

def app():
    mic = gr.Audio(sources=["microphone"], type="numpy", label="Record something")
    output = gr.Textbox(label="Result")

    demo = gr.Interface(
        fn=analyze,
        inputs=[mic],
        outputs=[output],
        title="Voice Progress AI (MVP)",
        description="Test app to confirm Gradio launches."
    )
    demo.launch()

if __name__ == "__main__":
    app()

