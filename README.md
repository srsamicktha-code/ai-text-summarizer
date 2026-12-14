# AI Text Summarizer

An AI-powered text summarization application designed to help students, researchers, and general learners understand lengthy content quickly and efficiently.

The application uses Google's Gemini AI model to generate meaningful summaries from plain text and PDF documents. Users can choose between three summary lengths based on their requirements.

## Features

- **Plain Text Input:** Paste or enter text directly into the application.
- **PDF Upload:** Upload PDF documents and extract their text for summarization.
- **Three Summary Modes:**
  - Short – Provides the main idea and essential points.
  - Medium – Includes main ideas and important supporting details.
  - Detailed – Provides a comprehensive summary of the important information.
- **AI-Powered Summarization:** Uses the Google Gemini API to generate summaries.
- **Original Text Display:** Displays the original content separately from the generated summary.
- **Word Count:** Displays the word count of both original text and generated summary.
- **Copy Summary:** Copy the generated summary to the clipboard.
- **Download Summary:** Download the generated summary.
- **Long Text Processing:** Splits lengthy input into manageable chunks when required and combines the results.
- **Error Handling:** Provides feedback for invalid input, API errors, and other processing issues.

## Technologies Used

### Frontend
- HTML
- CSS
- JavaScript

### Backend
- Python
- Flask

### AI Integration
- Google Gemini API
- Google Gen AI SDK

### Libraries
- PyMuPDF
- python-dotenv

## Project Structure

```text
ai-text-summarizer/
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
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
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

**Windows:**

```powershell
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Gemini API Key

Create a `.env` file in the project root directory.

Add the following configuration:

```env
GEMINI_API_KEY=your_actual_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Replace `your_actual_api_key` with your own Gemini API key.

Never upload your `.env` file or expose your API key publicly.

### 7. Run the Application

```bash
python backend/app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

## How to Use

1. Open the application in your browser.
2. Enter text or upload a PDF document.
3. Select the required summary length: Short, Medium, or Detailed.
4. Click the Summarize button.
5. View the original content and generated summary.
6. Check the original and summary word counts.
7. Copy or download the generated summary.

## Testing

The application can be tested using different types of input, including:

- Short text passages.
- Long text passages.
- Educational articles.
- PDF documents.
- Different summary lengths.
- Copy and download functionality.

Detailed test cases and their results are documented in the `tests/test_cases.md` file.

## Security

- API credentials are stored in the `.env` file.
- Sensitive configuration files should not be committed to GitHub.
- The application uses environment variables to access API credentials.

## Future Enhancements

- Support for additional document formats.
- Multiple language summarization.
- Improved summarization performance.
- Additional customization options.
- Enhanced document processing.

## Conclusion

AI Text Summarizer simplifies the process of understanding lengthy information by converting text and PDF documents into concise, meaningful summaries.

It aims to support students, researchers, and learners by making information easier to understand and review.

---

**Project:** AI Text Summarizer  
**Category:** Artificial Intelligence / Natural Language Processing  
**Primary Language:** Python
## Application Screenshots

The following screenshots demonstrate the working functionality of the AI Text Summarizer application.

### 1. Plain Text Summarization

This screenshot shows the application accepting plain text input and successfully generating an AI-powered summary.

![Plain Text Summarization](screenshots/plain-text-summary.png)

### 2. Empty Input Validation

This screenshot demonstrates the application's input validation. When the user attempts to generate a summary without entering any text, the application displays a message asking the user to provide input.

![Empty Input Validation](screenshots/empty-input-validation.png)