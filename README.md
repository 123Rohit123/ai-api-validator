
---

## ⚙️ Setup & Run

### 1. Clone repository

```bash
git clone https://github.com/123Rohit123/ai-api-validator.git
cd ai-api-validator
2. Create virtual environment
python3 -m venv venv
source venv/bin/activate
3. Install dependencies
python3 -m pip install -r requirements.txt
4. Set API key
export OPENAI_API_KEY="your_api_key"
5. Run application
python3 -m uvicorn main:app --reload

OR:

python3 -m uvicorn main:app --reload & sleep 2 && open http://127.0.0.1:8000
🧪 Example
Input

API Response

{
  "id": 1,
  "name": "Rohit"
}

Expected Schema

{
  "id": "number",
  "name": "string",
  "email": "string"
}
Output
{
  "missing_fields": ["email"],
  "type_issues": [],
  "suggestions": ["Add email field to API response"]
}
🔮 Future Improvements
Support nested JSON validation
Schema auto-generation
Integration with Swagger/OpenAPI
CI/CD validation tool
Multi-language API support
👨‍💻 Author

Rohit Deshpande

⭐ If you like this project, give it a star

---

# 🚀 Push to GitHub

```bash
git init
git add .
git commit -m "Day 8 - AI API Contract Validator"
git branch -M main
git remote add origin https://github.com/123Rohit123/ai-api-validator.git
git push -u origin main