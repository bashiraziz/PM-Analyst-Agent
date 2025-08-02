# app/tools/fetch_data_tool.py

def fetch_data(inputs):
    project_id = inputs.get("project_id", "unknown")
    return {"data": f"Dummy data for project {project_id}"}

tool_definition = {
    "type": "function",
    "function": {
        "name": "fetch_data",
        "description": "Fetches project data from internal source",
        "parameters": {
            "type": "object",
            "properties": {
                "project_id": {
                    "type": "string",
                    "description": "Project ID to fetch data for"
                }
            },
            "required": ["project_id"]
        }
    },
    "executor": fetch_data  # You register the function here (Agents SDK pattern)
}