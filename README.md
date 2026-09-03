# 🔬 ResearchMind · AI Research Agent

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/LangGraph-Multi--Agent-orange?style=for-the-badge" />
  <img src="https://img.shields.io/badge/LangChain-AI-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Streamlit-Web_App-red?style=for-the-badge&logo=streamlit" />
  <img src="https://img.shields.io/badge/Mistral-AI-purple?style=for-the-badge" />
</p>

<p align="center">
An autonomous multi-agent AI research assistant that searches the web, extracts detailed information from multiple sources concurrently, streams comprehensive reports live, and critically reviews its own output. Includes an interactive RAG chat module to query your final reports!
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

- 🔍 Search the internet and retrieve relevant URLs.
- 📄 Scrape multiple sources concurrently for deep textual context.
- ✍️ Stream a detailed, markdown-formatted research report.
- 🧐 Critique and score the generated report.

This workflow produces reports that are significantly more structured, informative, and reliable than a single-pass LLM response.

---

# ✨ Features

- 🤖 **Multi-Agent AI Architecture** powered by LangGraph.
- 🌐 **Live Web Search** using Tavily.
- ⚡ **Parallel Multi-Source Scraping** (Reads multiple URLs concurrently using ThreadPools).
- 📝 **Live Streaming Token Generation** (Watch your report type out live!).
- 🧐 **AI Critic** with quality scoring and feedback.
- 🧠 **RAG (Retrieval-Augmented Generation) Chat** to query the final report.
- 🎨 **Premium Cyber-Glass UI** (Frosted glassmorphism, dynamic gradients, animations).
- 📚 **Strict Anti-Hallucination Guardrails** to ensure factual fidelity.

---

# 🧠 Multi-Agent Workflow

```text
                User Query
                     │
                     ▼
          🔍 Search Agent
                     │ (Passes URLs)
                     ▼
          📄 Reader Agent (Parallel Scraping)
                     │
                     ▼
          ✍️ Writer Chain (Live Streaming)
                     │
                     ▼
          🧐 Critic Chain (Live Streaming)
                     │
                     ▼
          🧠 RAG Chat Module
```

---

# ⚙️ Pipeline

## 1️⃣ Search Agent

- Accepts the user's research topic.
- Injects current date context to ensure timeliness.
- Searches the web using Tavily Search.
- Retrieves exact source URLs, titles, and snippets.

---

## 2️⃣ Reader Agent

The Reader Agent:

- Receives the URLs provided by the Search Agent.
- Uses `concurrent.futures` to scrape up to 5 URLs **in parallel**.
- Cleans and extracts meaningful textual content using BeautifulSoup.

---

## 3️⃣ Writer Chain

Combines:

- Search results
- Deeply scraped multi-source text

Then streams a well-structured markdown report containing:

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
| Frontend | Streamlit (Custom CSS) |
| Agent Framework | LangGraph |
| LLM Framework | LangChain |
| LLM | Mistral AI |
| Search | Tavily API |
| Parallel I/O | `concurrent.futures` |
| Web Scraping | BeautifulSoup4 |
| HTTP Requests | Requests |
| Vector Store | FAISS (RAG) |

---

# 📂 Project Structure

```
ResearchMind/
│
├── app.py             # Streamlit frontend & UI logic
├── agents.py          # LangGraph agents and prompts
├── pipeline.py        # CLI runner for terminal execution
├── tools.py           # Parallel web scraper & Tavily tool
├── rag.py             # Knowledge base and chat retrieval
├── requirements.txt
├── README.md
└── .env
```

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

Create a file named `.env` and add:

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

### Terminal Mode

```bash
python pipeline.py
```

---

# 💡 Future Improvements

- Human-in-the-Loop (HITL) Checkpoints (approve sources before writing)
- Strict Fact-Checking Agent (cross-references claims against sources)
- Multimedia Retrieval (auto-embed images/charts)
- Data Visualization Agent (writes Python to plot charts)
- PDF / DOCX Export
- Citation Generation
- Arxiv & Google Scholar Integration
- Local LLM Support (Ollama)

---

# 🤝 Contributing

Contributions are always welcome.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature-name`)
3. Commit your changes (`git commit -m "Added new feature"`)
4. Push to GitHub (`git push origin feature-name`)
5. Open a Pull Request

---

# ⭐ If you like this project

Please consider giving it a ⭐ on GitHub.

It helps others discover the project and motivates future improvements.

---

# 👨💻 Author

**Souhardya Saha**

B.Tech 

Indian Institute of Technology Ropar

- GitHub: https://github.com/Souhardya05
