const inputText = document.getElementById("inputText");
const pdfInput = document.getElementById("pdfInput");

const originalCount = document.getElementById("originalCount");
const summaryCount = document.getElementById("summaryCount");

const summaryOutput = document.getElementById("summaryOutput");
const summarizeButton = document.getElementById("summarizeButton");

let currentSummary = "";
let selectedPDF = null;

function countWords(text) {
    const trimmed = text.trim();
    return trimmed ? trimmed.split(/\s+/).length : 0;
}

function updateWordCount() {
    originalCount.textContent =
        countWords(inputText.value) + " words";
}

inputText.addEventListener("input", () => {
    selectedPDF = null;
    pdfInput.value = "";
    document.getElementById("fileName").textContent =
        "No PDF selected";
    updateWordCount();
});

pdfInput.addEventListener("change", event => {
    const file = event.target.files[0];

    if (!file) return;

    if (!file.name.toLowerCase().endsWith(".pdf")) {
        alert("Please upload a PDF file.");
        pdfInput.value = "";
        return;
    }

    if (file.size > 20 * 1024 * 1024) {
        alert("PDF must be smaller than 20 MB.");
        pdfInput.value = "";
        return;
    }

    selectedPDF = file;
    inputText.value = "";

    document.getElementById("fileName").textContent =
        file.name;

    originalCount.textContent = "Waiting for PDF extraction";
});

document.getElementById("clearButton").addEventListener("click", () => {
    inputText.value = "";
    selectedPDF = null;
    pdfInput.value = "";

    document.getElementById("fileName").textContent =
        "No PDF selected";

    summaryOutput.textContent = "";
    summaryOutput.innerHTML = `
        <div class="empty-state">
            <h2>Your summary appears here</h2>
            <p>Submit text or upload a PDF to get started.</p>
        </div>
    `;

    currentSummary = "";

    originalCount.textContent = "0 words";
    summaryCount.textContent = "0 words";

    document.getElementById("status").textContent = "";

    document.getElementById("copyButton").disabled = true;
    document.getElementById("downloadButton").disabled = true;
});

function displaySummary(summary) {
    summaryOutput.replaceChildren();

    const lines = summary.split("\n").filter(line => line.trim());

    lines.forEach(line => {
        const p = document.createElement("p");
        p.textContent = line;
        summaryOutput.appendChild(p);
    });
}

summarizeButton.addEventListener("click", async () => {

    const text = inputText.value.trim();

    if (!text && !selectedPDF) {
        document.getElementById("status").textContent =
            "Please enter text or upload a PDF.";
        return;
    }

    const length =
        document.getElementById("summaryLength").value;

    const status = document.getElementById("status");

    summarizeButton.disabled = true;

    document.getElementById("buttonText").textContent =
        "Generating summary...";

    status.textContent =
        "Processing your document. Please wait.";

    summaryOutput.textContent = "Generating your summary...";

    document.getElementById("copyButton").disabled = true;
    document.getElementById("downloadButton").disabled = true;

    try {

        let response;

        if (selectedPDF) {

            const formData = new FormData();

            formData.append("file", selectedPDF);
            formData.append("length", length);

            response = await fetch("/api/summarize", {
                method: "POST",
                body: formData
            });

        } else {

            response = await fetch("/api/summarize", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    text: text,
                    length: length
                })
            });

        }

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Summary generation failed.");
        }

        currentSummary = data.summary;

        inputText.value = data.original_text;

        updateWordCount();

        originalCount.textContent =
            data.original_word_count + " words";

        summaryCount.textContent =
            data.summary_word_count + " words";

        displaySummary(currentSummary);

        status.textContent =
            "Summary generated successfully.";

        document.getElementById("copyButton").disabled = false;
        document.getElementById("downloadButton").disabled = false;

    } catch (error) {

        summaryOutput.textContent = "";

        status.textContent = error.message;

    } finally {

        summarizeButton.disabled = false;

        document.getElementById("buttonText").textContent =
            "Generate Summary";

    }

});

document.getElementById("copyButton").addEventListener("click", async () => {

    if (!currentSummary) return;

    try {
        await navigator.clipboard.writeText(currentSummary);
        document.getElementById("status").textContent =
            "Summary copied successfully.";
    } catch {
        document.getElementById("status").textContent =
            "Clipboard access failed. Select and copy the summary.";
    }

});

document.getElementById("downloadButton").addEventListener("click", () => {

    if (!currentSummary) return;

    const blob = new Blob(
        [currentSummary],
        { type: "text/plain;charset=utf-8" }
    );

    const url = URL.createObjectURL(blob);

    const link = document.createElement("a");

    link.href = url;
    link.download = "AI-Summary.txt";

    link.click();

    URL.revokeObjectURL(url);

});

updateWordCount();