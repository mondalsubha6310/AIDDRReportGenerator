# 🧠 AI DDR Report Generator

An intelligent system that converts raw inspection and thermal PDF reports into a structured **Detailed Diagnostic Report (DDR)**.

---

## 🚀 Features

* 📄 Extracts text and images from inspection & thermal PDFs
* 🔗 Merges multi-source data into a unified format
* ⚠️ Handles missing and conflicting information gracefully
* 🧾 Generates structured, client-ready DDR reports (Markdown)
* 🤖 Supports AI-powered report generation (with fallback support)
* 🆓 Works even without API (rule-based fallback system)

---

## 🛠️ Tech Stack

* **Python**
* **PyMuPDF (fitz)** – PDF parsing
* **OpenAI API** – AI-based report generation *(optional)*
* **python-dotenv** – Environment variable management
* **Markdown** – Report output

---

## 📂 Project Structure

```
AIDDRReportGenerator/
│
├── Data/                  # Input PDF files
│   ├── sample_inspection.pdf
│   └── sample_thermal.pdf
│
├── output/                # Generated outputs
│   ├── DDR_Report.md
│   └── images/
│
├── src/
│   ├── main.py            # Entry point
│   ├── extractor.py       # PDF text & image extraction
│   ├── processor.py       # Data cleaning & merging
│   ├── ai_engine.py       # AI / fallback report generation
│   └── report_generator.py # Markdown report creation
│
├── .env                   # API keys (not pushed to GitHub)
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ How to Run

### 1️⃣ Clone the repository

```bash
git clone https://github.com/yourusername/AIDDRReportGenerator.git
cd AIDDRReportGenerator
```

### 2️⃣ Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3️⃣ (Optional) Add OpenAI API Key

Create a `.env` file:

```env
OPENAI_API_KEY=your_api_key_here
```

> ⚠️ If no API key is provided, the system will use a fallback (non-AI) report generator.

---

### 4️⃣ Run the project

```bash
python src/main.py
```

---

## 📌 Output

* 📄 `output/DDR_Report.md` → Final structured report
* 🖼️ `output/images/` → Extracted images from PDFs

---

## 💡 Example Use Cases

* Property inspection analysis
* Thermal imaging diagnostics
* Automated report generation for engineers
* Real estate technical reporting

---

## 🔒 Security Note

* Never expose your `.env` file or API keys publicly
* Always add `.env` to `.gitignore`

---

## 🚀 Future Improvements

* Web-based UI (React + FastAPI)
* PDF export instead of Markdown
* Advanced AI summarization & anomaly detection
* Multi-language support

---

## 👨‍💻 Author

**Sudip Mondal**
B.Tech CSE | AI & Software Development Enthusiast

---

## ⭐ Support
