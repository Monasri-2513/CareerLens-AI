# CareerLens AI 🎯
### AI-Powered Resume and Job Description Analyzer

CareerLens AI is a Python-based application that analyzes a candidate's resume against a job description. It identifies matching and missing skills, calculates a compatibility score, evaluates semantic similarity, and generates a personalized learning roadmap to help candidates improve their job readiness.

## 🚀 Features

- **Resume Upload:** Upload PDF resumes for text extraction.
- **OCR Support:** Extract text from scanned PDF resumes using Tesseract OCR.
- **Job Description Analysis:** Extract relevant skills from job descriptions.
- **Intelligent Skill Matching:** Identify exact matches, equivalent matches, related skills, missing skills, and additional skills.
- **Semantic Similarity:** Compare resume and job description content using FastEmbed embeddings.
- **Compatibility Score:** Calculate an overall score using skill matching and semantic similarity.
- **AI-Powered Feedback:** Generate resume strengths, weaknesses, recommendations, and interview questions using Google Gemini.
- **Fallback Analysis:** Provide locally generated feedback when the Gemini service is unavailable.
- **Personalized Learning Roadmap:** Generate weekly learning objectives, practical exercises, and mini-projects for missing skills.
- **Downloadable Report:** Export the complete resume analysis as a Markdown report.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Streamlit | Web application interface |
| PyMuPDF | PDF text extraction |
| Tesseract OCR | Scanned PDF text extraction |
| Pillow | Image processing |
| FastEmbed | Text embeddings |
| Scikit-learn | Cosine similarity calculation |
| Google Gemini API | AI-powered resume feedback |
| Pydantic | Structured AI responses |
| python-dotenv | Environment variable management |

## 📂 Project Structure

```text
CareerLens AI/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
│
├── modules/
│   ├── __init__.py
│   ├── resume_parser.py
│   ├── jd_parser.py
│   ├── skill_extractor.py
│   ├── embedding_engine.py
│   ├── matching_engine.py
│   ├── scoring_engine.py
│   ├── llm_analyzer.py
│   ├── roadmap_generator.py
│   ├── job_comparison.py
│   ├── report_generator.py
│   └── analysis_pipeline.py
│
└── utils/
    ├── __init__.py
    ├── config.py
    └── text_cleaner.py
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd CareerLens-AI
```

Replace the repository URL with your actual GitHub repository URL.

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.8-flash
```

Keep your actual API key private. Never upload your `.env` file to GitHub.

### 6. Install Tesseract OCR

Install Tesseract OCR and ensure its executable path is configured correctly in the resume parser.

### 7. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 🔍 How It Works

1. The user uploads a resume in PDF format.
2. The application extracts resume text using PyMuPDF and OCR when necessary.
3. The user provides a job description.
4. The skill extraction module identifies relevant skills from both documents.
5. The matching engine compares the extracted skills.
6. The embedding engine calculates semantic similarity.
7. The scoring engine calculates the overall compatibility score.
8. The AI analyzer generates feedback and interview questions when Gemini is available.
9. The roadmap generator creates a personalized learning plan.
10. The report generator prepares a downloadable analysis report.

## 📊 Compatibility Score

The overall compatibility score is calculated using:

**Compatibility Score = (Skill Match × 0.70) + (Semantic Similarity × 0.30)**

The application uses the following categories:

- 80–100: Strong Match
- 60–79.99: Good Match
- 40–59.99: Partial Match
- Below 40: Low Match

## 🧠 AI Feedback and Fallback

CareerLens AI uses the Google Gemini API for contextual resume feedback.

If the Gemini service is temporarily unavailable, the application generates a local fallback analysis using the available skill-matching results.

Fallback feedback is clearly distinguished from Gemini-generated feedback.

## 🔮 Future Improvements

- Improve skill extraction using advanced NLP techniques.
- Add support for additional resume formats.
- Improve AI feedback reliability and error handling.
- Add resume improvement suggestions based on job requirements.
- Introduce job comparison and analysis features.
- Improve report formatting and visualization.

## 👩‍💻 Project Purpose

CareerLens AI was developed to explore the practical application of Python, NLP, semantic similarity, embeddings, OCR, and generative AI in career preparation.

It aims to help job seekers understand how closely their resumes align with job requirements and identify areas for improvement.

---

**CareerLens AI** — Understand your resume. Identify your gaps. Prepare for your next opportunity.
