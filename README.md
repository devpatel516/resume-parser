# AI Resume Parser & Analyzer

A Flask-based web application that allows users to analyze their resumes against a target job role. Leveraging the power of Google Gemini (via LangChain), it parses resumes, extracts matching skills, identifies missing competencies, generates a personalized roadmap, and suggests tailored interview questions.

---

## 🚀 Features

- **User Authentication**: Secure Sign-Up, Login, and Logout functionality.
- **Resume Upload**: Upload resumes in PDF format (built-in parsing using PyPDF2).
- **AI-Powered Analysis**: Uses `gemini-2.5-flash` to evaluate the resume against a specific target role.
- **Skill Gap Analysis**: Separates existing skills from missing ones based on the user's career goals.
- **Interactive Roadmap**: Generates a clear pathway to acquire the missing skills.
- **Tailored Interview Questions**: Produces relevant questions to help the user prepare.
- **History Logs**: Saves analysis reports in a TiDB database to view past evaluations.

---

## 🛠️ Tech Stack

- **Backend**: Python, Flask
- **AI/LLM Integration**: Google Gemini 2.5 Flash (`langchain-google-genai`)
- **Database ORM**: SQLAlchemy, PyMySQL
- **Database**: TiDB Serverless (MySQL-compatible)
- **PDF Parser**: PyPDF2
- **Frontend**: HTML5 (JinJa2 templates), CSS3

---

## 📂 Project Structure

```text
Resume Parser/
│
├── static/
│   └── style.css            # Stylesheets for the frontend pages
├── templates/
│   ├── base.html            # Base Jinja template with common layout
│   ├── login.html           # Login page
│   ├── signup.html          # Sign-up page
│   ├── dashboard.html       # Resume upload and result dashboard
│   └── history.html         # Saved analysis history
│
├── ai.py                    # LangChain and Google Gemini integration
├── app.py                   # Main Flask application with routing & endpoints
├── db.py                    # Database engine and SQLAlchemy session setup
├── models.py                # Database models (User, Reports)
├── isrgrootx1.pem           # Root certificate for SSL/TLS database connection
│
├── .env                     # Local environment variables (API keys)
├── .gitignore               # Ignored files and folders for Git
├── requirements.txt         # Project dependencies list
└── README.md                # Project documentation
```

---

## ⚙️ Installation & Setup

Follow these steps to set up and run the application locally:

### 1. Clone the Repository
Go to your workspace directory and open your terminal.
```bash
git clone <your-repository-url>
cd "Resume Parser"
```

### 2. Set Up a Virtual Environment
Create and activate a virtual environment to manage dependencies:
- **Windows (PowerShell)**:
  ```powershell
  python -m venv venv
  .\venv\Scripts\Activate.ps1
  ```
- **macOS / Linux**:
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```

### 3. Install Dependencies
Install all required libraries from the `requirements.txt` file:
```bash
pip install -r requirements.txt
```

### 4. Database Setup
The application connects to a **TiDB Serverless** instance using SSL verification:
1. Ensure the root certificate `isrgrootx1.pem` is placed in the project directory.
2. The database connection URL is defined in `db.py`. To customize the database connection, modify `DATABASE_URL` in [db.py](file:///d:/B.Tech/Projects/2_Python/Resume%20Parser/db.py):
   ```python
   DATABASE_URL = "mysql+pymysql://<user>:<password>@<host>:4000/<db_name>"
   ```

### 5. Environment Configuration
Create a `.env` file in the root folder of the project (if it doesn't already exist) and add your Google Gemini API key:
```env
GOOGLE_API_KEY="your_gemini_api_key_here"
```

### 6. Run the Application
Start the Flask development server:
```bash
python app.py
```
The server will run on `http://127.0.0.1:5000/`. Open it in your web browser to start using the app.

---
