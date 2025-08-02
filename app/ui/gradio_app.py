import gradio as gr
import pandas as pd
from io import StringIO
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = OpenAI(
    api_key=GEMINI_API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta"
)

df_global = None
filtered_df = None

def handle_upload(file):
    global df_global, filtered_df
    if file is None:
        return "Please upload a CSV file.", None, None
    try:
        with open(file.name, "r", encoding="utf-8") as f:
            content = f.read()
        df_global = pd.read_csv(StringIO(content))
        filtered_df = df_global.copy()
        temp_path = "filtered_data.csv"
        filtered_df.to_csv(temp_path, index=False)
        return "✅ File uploaded successfully!", df_global.head(), temp_path
    except Exception as e:
        return f"❌ Failed to load file: {e}", None, None

def ask_question(question):
    global df_global
    if df_global is None:
        return "⚠️ Please upload a CSV file first.", None
    prompt = f"""You are a project performance analyst AI. Analyze the dataset and answer the question concisely without explanation steps. Return only the answer in plain text, no mardown needed. Add a short summary of the answer in 1-4 sentences. The 

Dataset:
{df_global.head(50).to_markdown(index=False)}

Question: {question}
"""
    try:
        response = client.chat.completions.create(
            model="gemini-1.5-flash",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content.strip(), "filtered_data.csv"
    except Exception as e:
        return f"❌ Gemini API error: {e}", None

def suggest_questions():
    global df_global
    if df_global is None:
        return "⚠️ Please upload a CSV file first."
    prompt = f"""Suggest 5 concise natural language questions a business user might ask based on this dataset:
{df_global.head(10).to_markdown(index=False)}"""
    try:
        response = client.chat.completions.create(
            model="gemini-1.5-flash",
            messages=[{"role": "user", "content": prompt}]
        )
        # Strip markdown bullets or formatting
        text = response.choices[0].message.content.strip()
        clean = text.replace("**", "").replace("* ", "").replace("-", "").strip()
        return clean
    except Exception as e:
        return f"❌ Gemini API error: {e}"

def clear_question_and_response():
    return "", "", ""

def reset_all():
    global df_global, filtered_df
    df_global = None
    filtered_df = None
    return "", None, None, "", "", "", None

# UI Layout
with gr.Blocks() as demo:
    gr.Markdown("# 📊 Project Performance Analyzer using Gemini Flash")
    gr.Markdown("### 📥 [Download Sample CSV File](https://huggingface.co/spaces/bashiraziz/Project-Performance-Agent/blob/main/project_performance_sample_file.csv)")

    with gr.Row():
        reset_btn = gr.Button("🔁 Reset App")
        file_input = gr.File(label="Upload CSV File", file_types=[".csv"])
        upload_status = gr.Textbox(label="Upload Status", interactive=False)

    preview = gr.Dataframe(label="CSV Preview")
    download_button = gr.File(label="📥 Download filtered CSV", visible=False)

    question_input = gr.Textbox(label="Ask Gemini", placeholder="Which projects have CPI < 1?", lines=1, interactive=True)
    ai_output = gr.Textbox(label="AI Response", lines=6)
    clear_button = gr.Button("🧹 Clear")
    send_button = gr.Button("🚀 Send")
    suggest_btn = gr.Button("💡 Suggest Questions")
    suggested_qs = gr.Textbox(label="Suggested Questions", lines=5, interactive=False)

    file_input.change(fn=handle_upload, inputs=[file_input], outputs=[upload_status, preview, download_button])

    send_button.click(fn=ask_question, inputs=[question_input], outputs=[ai_output, download_button])
    question_input.submit(
    fn=ask_question,
    inputs=[question_input],
    outputs=[ai_output, download_button]
)
    clear_button.click(
    fn=lambda: ("", ""),
    inputs=[],
    outputs=[question_input, ai_output]
)
    suggest_btn.click(fn=suggest_questions, outputs=[suggested_qs])

    reset_btn.click(
        fn=reset_all,
        inputs=[],
        outputs=[upload_status, preview, download_button, question_input, ai_output, suggested_qs, file_input]
    )

if __name__ == "__main__":
    demo.launch(share=True)