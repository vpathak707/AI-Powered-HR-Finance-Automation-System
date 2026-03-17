# =========================
# FILE: backend/main.py
# =========================

from fastapi import FastAPI, UploadFile, File
from services.resume_parser import parse_resume
from services.invoice_extractor import extract_invoice
from services.workflow_engine import run_workflow

app = FastAPI()

@app.get("/")
def home():
    return {"message": "AI Automation सिस्टम running 🚀"}

@app.post("/upload-resume/")
async def upload_resume(file: UploadFile = File(...)):
    content = await file.read()
    result = parse_resume(content)
    run_workflow("resume", result)
    return result

@app.post("/upload-invoice/")
async def upload_invoice(file: UploadFile = File(...)):
    content = await file.read()
    result = extract_invoice(content)
    run_workflow("invoice", result)
    return result


# =========================
# FILE: backend/services/resume_parser.py
# =========================

import io
from PyPDF2 import PdfReader


def parse_resume(file_bytes):
    pdf = PdfReader(io.BytesIO(file_bytes))
    text = ""

    for page in pdf.pages:
        text += page.extract_text()

    # VERY SIMPLE EXTRACTION (upgrade with LLM later)
    return {
        "name": text.split("\n")[0],
        "skills": ["Python", "AI"] if "Python" in text else [],
        "raw_text": text[:500]
    }


# =========================
# FILE: backend/services/invoice_extractor.py
# =========================

import pytesseract
from PIL import Image
import io


def extract_invoice(file_bytes):
    image = Image.open(io.BytesIO(file_bytes))
    text = pytesseract.image_to_string(image)

    return {
        "raw_text": text,
        "amount": "Detected via regex later",
        "vendor": "Extract later"
    }


# =========================
# FILE: backend/services/workflow_engine.py
# =========================


def run_workflow(type_, data):
    if type_ == "resume":
        print("[Workflow] Resume processed:", data["name"])

    elif type_ == "invoice":
        print("[Workflow] Invoice processed")


# =========================
# FILE: requirements.txt
# =========================

fastapi
uvicorn
pypdf2
pytesseract
pillow


# =========================
# FILE: frontend/dashboard.html
# =========================

"""
<!DOCTYPE html>
<html>
<head>
    <title>AI Automation Dashboard</title>
</head>
<body>
    <h1>Upload Resume</h1>
    <input type="file" id="resumeFile" />
    <button onclick="uploadResume()">Upload</button>

    <h1>Upload Invoice</h1>
    <input type="file" id="invoiceFile" />
    <button onclick="uploadInvoice()">Upload</button>

    <pre id="output"></pre>

<script>
async function uploadResume() {
    let file = document.getElementById("resumeFile").files[0];
    let formData = new FormData();
    formData.append("file", file);

    let res = await fetch("http://localhost:8000/upload-resume/", {
        method: "POST",
        body: formData
    });

    let data = await res.json();
    document.getElementById("output").innerText = JSON.stringify(data, null, 2);
}

async function uploadInvoice() {
    let file = document.getElementById("invoiceFile").files[0];
    let formData = new FormData();
    formData.append("file", file);

    let res = await fetch("http://localhost:8000/upload-invoice/", {
        method: "POST",
        body: formData
    });

    let data = await res.json();
    document.getElementById("output").innerText = JSON.stringify(data, null, 2);
}
</script>
</body>
</html>
"""


# =========================
# RUN INSTRUCTIONS
# =========================

"""
1. pip install -r requirements.txt
2. uvicorn main:app --reload
3. Open dashboard.html in browser
"""