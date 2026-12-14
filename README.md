# AI Text Summarizer

An AI-powered text summarization application that helps students and readers understand lengthy content quickly. It uses Google's Gemini AI to generate concise, meaningful summaries from pasted text and uploaded PDF documents.

Users can choose between Short, Medium, and Detailed summaries according to their needs.

## Features

- **Text Input:** Paste or enter text directly into the application.
- **PDF Upload:** Upload PDF documents to summarize their contents.
- **Multiple Summary Modes:** Generate Short, Medium, or Detailed summaries.
- **AI-Powered Summarization:** Uses Google's Gemini API to generate meaningful summaries.
- **Original Text Display:** View the original content separately from the generated summary.
- **Word Count:** Displays the word count of the original text and generated summary.
- **Copy Summary:** Copy the generated summary easily.
- **Download Summary:** Download the generated summary for future reference.
- **Long Text Processing:** Splits lengthy content into smaller chunks and combines their summaries while preserving the original meaning.
- **Input Validation:** Handles empty inputs and invalid file submissions.

## Screenshots

### 1. Plain Text Summarization

![Plain Text Summary](ScreenShots/plain-text-summary.png)

### 2. Empty Input Validation

![Empty Input Validation](ScreenShots/empty-input-validation%20%282%29.png)

## Project Structure

```text
AI-Text-Summarizer/
│
├── backend/
│   ├── app.py
│   ├── summarizer.py
│   ├── llm_handler.py
│   └── text_processor.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── data/
│   └── sample_articles.txt
│
├── tests/
│   └── test_cases.md
│
├── ScreenShots/
│   ├── plain-text-summary.png
│   └── empty-input-validation (2).png
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development and text processing |
| Flask | Web application framework |
| Google Gemini API | AI-powered text summarization |
| HTML | Frontend structure |
| CSS | Frontend styling |
| JavaScript | Frontend functionality |
| PyMuPDF | PDF text extraction |
| python-dotenv | Environment variable management |
| Git & GitHub | Version control and project hosting |

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/srsamicktha-code/ai-text-summarizer.git
```

### 2. Navigate to the Project Folder

```bash
cd ai-text-summarizer
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Gemini API Key

Create a `.env` file in the project's root directory and add:

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
```

Replace `your_api_key_here` with your own Gemini API key.

**Important:** Keep your API key private. Never upload your `.env` file to GitHub.

### 7. Run the Application

```bash
python backend/app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## How It Works

1. The user enters text or uploads a PDF document.
2. The application extracts and processes the input content.
3. The user selects a preferred summary length: Short, Medium, or Detailed.
4. The backend processes the content and sends the summarization request to the Gemini API.
5. For lengthy inputs, the application processes the content in smaller chunks and combines the resulting summaries.
6. The generated summary is displayed separately from the original content.
7. The user can view word counts, copy the summary, or download it.

## Testing

The project includes test cases covering different application scenarios, including:

- Plain text summarization.
- PDF document upload.
- Short, Medium, and Detailed summary generation.
- Empty input validation.
- Invalid file handling.
- Word count functionality.
- Long text processing.

Refer to `tests/test_cases.md` for the test cases.

## Future Improvements

- Support for additional document formats.
- Multilingual text summarization.
- Improved summary customization.
- Additional export formats.

## Author

**Samicktha S R**

B.Tech – Artificial Intelligence and Data Science

GitHub: [srsamicktha-code](https://github.com/srsamicktha-code)
