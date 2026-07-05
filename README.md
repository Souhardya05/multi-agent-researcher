# 🔬 ResearchMind · AI Research Agent

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/LangGraph-Multi--Agent-orange?style=for-the-badge" />
  <img src="https://img.shields.io/badge/LangChain-AI-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Streamlit-Web_App-red?style=for-the-badge&logo=streamlit" />
  <img src="https://img.shields.io/badge/Mistral-AI-purple?style=for-the-badge" />
</p>

<p align="center">
An autonomous multi-agent AI research assistant that searches the web, extracts detailed information, writes comprehensive reports, and critically reviews its own output.
</p>

---

# 🚀 Live Demo

### 🌐 Try it here

**https://multi-agent-researcher-qgujswzncj3dkpih79rnyr.streamlit.app/**

---

# 📖 Overview

ResearchMind is a **multi-agent AI research system** built using **LangGraph**, **LangChain**, **Mistral AI**, and **Streamlit**.

Instead of relying on a single LLM response, ResearchMind divides the research process into multiple intelligent agents.

Each agent performs one specialized task:

- 🔍 Search the internet
- 📄 Read and scrape the most relevant source
- ✍️ Generate a detailed research report
- 🧐 Critique and score the generated report

This workflow produces reports that are significantly more structured, informative, and reliable than a single-pass LLM response.

---

# ✨ Features

- 🤖 Multi-Agent AI Architecture
- 🌐 Live Web Search using Tavily
- 📄 Intelligent Web Scraping
- 📝 Automatically Generated Markdown Reports
- 🧐 AI Critic with Quality Score
- ⚡ Built using LangGraph State Machine
- 🎯 Streamlit User Interface
- 📚 Proper Sources & References
- 🔄 End-to-End Autonomous Workflow

---

# 🧠 Multi-Agent Workflow

```text
                User Query
                     │
                     ▼
          🔍 Search Agent
                     │
                     ▼
          📄 Reader Agent
                     │
                     ▼
          ✍️ Writer Chain
                     │
                     ▼
          🧐 Critic Chain
                     │
                     ▼
          Final Research Report
```

---

# ⚙️ Pipeline

## 1️⃣ Search Agent

- Accepts the user's research topic.
- Searches the web using Tavily Search.
- Retrieves:
  - Titles
  - URLs
  - Snippets
  - Recent information

Output:
```
Search Results
├── Title
├── URL
└── Summary
```

---

## 2️⃣ Reader Agent

The Reader Agent:

- Selects the most relevant webpage.
- Downloads the page.
- Removes unnecessary HTML.
- Extracts meaningful textual content.

Technologies:

- BeautifulSoup
- Requests

---

## 3️⃣ Writer Chain

Combines:

- Search results
- Scraped webpage content

Then generates a well-structured markdown report containing:

- Introduction
- Background
- Key Findings
- Detailed Analysis
- Conclusion
- References

---

## 4️⃣ Critic Chain

Acts like a reviewer.

It evaluates:

- Accuracy
- Clarity
- Completeness
- Structure
- Readability

Returns:

- Overall Score (/10)
- Strengths
- Weaknesses
- Suggestions for Improvement

---

# 🏗️ Tech Stack

| Category | Technology |
|----------|------------|
| Frontend | Streamlit |
| Agent Framework | LangGraph |
| LLM Framework | LangChain |
| LLM | Mistral AI |
| Search | Tavily API |
| Web Scraping | BeautifulSoup4 |
| HTTP Requests | Requests |
| Language | Python |

---

# 📂 Project Structure

```
ResearchMind/
│
├── app.py
├── agents.py
├── pipeline.py
├── tools.py
├── requirements.txt
├── README.md
└── .env
```

### File Descriptions

### `app.py`

- Streamlit frontend
- User interface
- Displays reports
- Displays critic feedback

---

### `agents.py`

Contains:

- LangGraph workflow
- Prompt templates
- LLM initialization
- Search Agent
- Reader Agent
- Writer Agent
- Critic Agent

---

### `pipeline.py`

CLI runner.

Useful for:

- Testing
- Debugging
- Running the workflow without Streamlit

Run:

```bash
python pipeline.py
```

---

### `tools.py`

Contains custom LangChain tools:

- Tavily Search Tool
- BeautifulSoup Web Scraper

---

# 🛠 Installation

## 1. Clone Repository

```bash
git clone https://github.com/Souhardya05/multi-agent-researcher.git

cd ResearchMind
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create a file named:

```
.env
```

Add:

```env
MISTRAL_API_KEY=your_mistral_api_key

TAVILY_API_KEY=your_tavily_api_key
```

---

## 5. Run the Application

### Streamlit UI

```bash
streamlit run app.py
```

---

### Terminal Mode

```bash
python pipeline.py
```

---

# 🧪 Example Query

```
Topic:

Future of Quantum Computing
```

Generated Output:

```
✔ Web Search

✔ Deep Scraping

✔ Research Report

✔ Critic Score

9.2/10
```

---

# 💡 Future Improvements

- PDF Export
- DOCX Export
- Multi-source Reading
- Citation Generation
- Arxiv Support
- Google Scholar Integration
- Local LLM Support
- Report History
- Chat with Generated Report
- Follow-up Question Answering
- Vector Database Integration
- RAG Support

---

# 🤝 Contributing

Contributions are always welcome.

1. Fork the repository

2. Create a feature branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Added new feature"
```

4. Push to GitHub

```bash
git push origin feature-name
```

5. Open a Pull Request

---

# ⭐ If you like this project

Please consider giving it a ⭐ on GitHub.

It helps others discover the project and motivates future improvements.

---

# 👨‍💻 Author

**Souhardya Saha**

B.Tech 

Indian Institute of Technology Ropar

- GitHub: https://github.com/Souhardya05

---

# 📜 License

This project is licensed under the MIT License.

Feel free to use, modify, and distribute it.
