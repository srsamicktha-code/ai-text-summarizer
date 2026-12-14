from pathlib import Path
from io import BytesIO

import fitz

from flask import Flask, request, jsonify, send_from_directory
from dotenv import load_dotenv

from summarizer import summarize_text
from text_processor import clean_text, count_words

ROOT = Path(__file__).resolve().parent.parent
FRONTEND = ROOT / "frontend"

load_dotenv(ROOT / ".env")

app = Flask(__name__, static_folder=str(FRONTEND), static_url_path="")

app.config["MAX_CONTENT_LENGTH"] = 20 * 1024 * 1024

def extract_pdf_text(file):

    try:
        pdf_bytes = file.read()

        document = fitz.open(
            stream=pdf_bytes,
            filetype="pdf"
        )

        if document.is_encrypted:
            document.close()
            raise ValueError(
                "Password-protected PDFs are not supported."
            )

        if document.page_count > 300:
            document.close()
            raise ValueError(
                "PDF cannot contain more than 300 pages."
            )

        pages = []

        for page in document:
            pages.append(page.get_text("text"))

        document.close()

        extracted_text = "\n\n".join(pages)

        if not extracted_text.strip():
            raise ValueError(
                "No readable text found. This may be a scanned PDF. "
                "Please upload a text-based PDF."
            )

        return extracted_text

    except fitz.FileDataError as error:
        raise ValueError("Invalid or damaged PDF file.") from error

@app.route("/")
def home():

    return send_from_directory(
        FRONTEND,
        "index.html"
    )

@app.route("/api/summarize", methods=["POST"])
def summarize():

    try:

        if request.is_json:

            data = request.get_json()

            original_text = data.get("text", "")
            length = data.get("length", "medium")

        elif "file" in request.files:

            uploaded_file = request.files["file"]

            length = request.form.get("length", "medium")

            if not uploaded_file.filename:
                return jsonify({
                    "error": "Please select a PDF file."
                }), 400

            if not uploaded_file.filename.lower().endswith(".pdf"):
                return jsonify({
                    "error": "Only PDF files are supported."
                }), 400

            original_text = extract_pdf_text(uploaded_file)

        else:

            return jsonify({
                "error": "Please provide text or upload a PDF."
            }), 400

        original_text = clean_text(original_text)

        if not original_text:
            return jsonify({
                "error": "No readable text was provided."
            }), 400

        if len(original_text) > 2_000_000:
            return jsonify({
                "error": "Document is too large to process."
            }), 413

        original_word_count = count_words(original_text)

        if original_word_count < 20:
            return jsonify({
                "error": "Please provide at least 20 words."
            }), 400

        summary = summarize_text(
            original_text,
            length=length
        )

        return jsonify({
            "original_text": original_text,
            "summary": summary,
            "original_word_count": original_word_count,
            "summary_word_count": count_words(summary)
        })

    except ValueError as error:

        return jsonify({
            "error": str(error)
        }), 400

    except RuntimeError as error:

        return jsonify({
            "error": str(error)
        }), 503

    except Exception:

        app.logger.exception("Summarization failed")

        return jsonify({
            "error": "Unexpected server error. Check the terminal."
        }), 500

@app.errorhandler(413)
def file_too_large(error):

    return jsonify({
        "error": "File exceeds the 20 MB upload limit."
    }), 413

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )