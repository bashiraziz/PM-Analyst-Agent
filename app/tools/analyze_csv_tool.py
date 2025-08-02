# app/tools/analyze_csv_tool.py

import pandas as pd
from io import StringIO

def analyze_csv(inputs):
    csv_content = inputs.get("csv_content", "")
    question = inputs.get("question", "")

    try:
        df = pd.read_csv(StringIO(csv_content))
        # For simplicity, let's answer by showing top 5 rows and counting projects with CPI < 1
        if "CPI" in df.columns:
            count = df[df["CPI"] < 1].shape[0]
            return {
                "answer": f"Top 5 records:\n{df.head().to_markdown(index=False)}\n\nProjects with CPI < 1: {count}"
            }
        else:
            return {"answer": "❌ 'CPI' column not found in the dataset."}
    except Exception as e:
        return {"answer": f"❌ Failed to analyze CSV: {e}"}

tool_definition = {
    "type": "function",
    "function": {
        "name": "analyze_csv",
        "description": "Analyze a CSV dataset and answer a user question about it.",
        "parameters": {
            "type": "object",
            "properties": {
                "csv_content": {"type": "string", "description": "Entire CSV content as string."},
                "question": {"type": "string", "description": "Question to ask about the dataset."}
            },
            "required": ["csv_content", "question"]
        }
    },
    "executor": analyze_csv
}