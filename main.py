from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, JSONResponse
from openai import OpenAI
import json

app = FastAPI()
client = OpenAI()


@app.get("/", response_class=HTMLResponse)
def home():
    return """
<!DOCTYPE html>
<html>
<head>
<title>AI API Validator</title>
<style>
body { font-family: Arial; background:#f4f6f8; padding:40px; }
.container { max-width:900px; margin:auto; background:white; padding:30px; border-radius:16px; }
textarea, button { width:100%; padding:12px; margin-top:12px; }
button { background:black; color:white; }
.result { margin-top:20px; background:#f9fafb; padding:20px; }
</style>
</head>
<body>
<div class="container">
<h1>AI API Contract Validator</h1>

<label>API Response</label>
<textarea id="response" rows="6"></textarea>

<label>Expected Schema</label>
<textarea id="schema" rows="6"></textarea>

<button onclick="validate()">Validate</button>

<div id="output" class="result"></div>
</div>

<script>
async function validate(){
    const formData = new FormData();
    formData.append("response", document.getElementById("response").value);
    formData.append("schema", document.getElementById("schema").value);

    const res = await fetch("/validate",{method:"POST",body:formData});
    const data = await res.json();

    document.getElementById("output").innerText = JSON.stringify(data,null,2);
}
</script>
</body>
</html>
"""


@app.post("/validate")
def validate(response: str = Form(...), schema: str = Form(...)):

    prompt = f"""
Compare API response with schema.

Return JSON:
{{
  "missing_fields": [],
  "type_issues": [],
  "suggestions": []
}}

Response:
{response}

Schema:
{schema}
"""

    res = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":prompt}],
        temperature=0.2
    )

    content = res.choices[0].message.content.strip()
    content = content.replace("```json","").replace("```","").strip()

    return JSONResponse(json.loads(content))