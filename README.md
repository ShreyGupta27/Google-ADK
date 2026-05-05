# 🤖 AI Healthcare Trends Multi-Agent System

## Overview

This project implements a **multi-agent LLM-based pipeline** to generate structured insights on **AI in healthcare**.

It uses a modular agent architecture where each agent performs a specific task:

* Fetching and summarizing recent developments
* Extracting meaningful trends
* Producing a final curated report

The system is designed for **automated research summarization and trend analysis**.

## 🧠 Architecture

The system consists of three agents:

### 1. **NewsAgent**

* **Purpose:** Summarizes recent developments in AI in healthcare
* **Output:** 5 concise bullet points
* **Constraint:** Focuses on recent (~last 6 months) information

### 2. **TrendAgent**

* **Purpose:** Identifies key trends from summaries
* **Output:** Top 3 emerging trends
* **Details:** Each trend includes a short explanation (2–3 sentences)

### 3. **HealthcareCurator (Root Agent)**

* **Role:** Orchestrator agent
* **Responsibilities:**

  * Calls `NewsAgent`
  * Passes output to `TrendAgent`
  * Combines results into a structured final report

## 🔄 Workflow

```
User Query
   ↓
NewsAgent → Generates summaries
   ↓
TrendAgent → Extracts trends
   ↓
HealthcareCurator → Final structured report
```

---

## ⚙️ Tech Stack

* LLM Framework: `google.adk.agents`
* Model: `gemini-1.5-flash`
* Architecture: Multi-agent orchestration

## 🚀 Getting Started

### 1. Install Dependencies

Ensure you have access to the Google ADK environment.

```bash
pip install google-adk   # or relevant package
```
> Note: The exact package name may vary depending on your setup.

### 2. Run the Agent

```python
from agent import root_agent

response = root_agent.run("Generate AI healthcare trends report")
print(response)
```
## 🎯 Use Cases

* Healthcare market research
* AI trend analysis
* Automated report generation
* Newsletter or content creation
* Executive briefings

## ⚠️ Limitations

* Relies on LLM knowledge (may not include real-time data)
* No external API/news scraping integration
* Output quality depends on prompt design and model behavior


## 🔮 Future Improvements

* Integrate real-time news APIs (e.g., NewsAPI, Google News)
* Add source attribution and citations
* Introduce evaluation metrics for trend quality
* Enable domain customization (e.g., finance, biotech)
* Deploy as an API (FastAPI wrapper)

## 🧾 License

Copyright (c) 2026 Shrey Gupta. All rights reserved.

Unauthorized copying, modification, or distribution of this software, via any medium, is strictly prohibited.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

## 👨‍💻 Author

Shrey Gupta (ShreyGupta27)
