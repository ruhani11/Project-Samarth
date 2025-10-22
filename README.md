# 🌧️ Project Samarth — Intelligent Rainfall Q&A System

## 📘 Overview
**Project Samarth** is a prototype intelligent Q&A system built over **open government rainfall datasets** from [data.gov.in](https://data.gov.in/).  
It enables **policy analysts and researchers** to ask natural-language questions about India's rainfall trends and comparisons, with every insight traced to authentic **IMD (Indian Meteorological Department)** data.

---

## 🎯 Objective
To bridge the gap between vast but inconsistent public data sources and actionable climate insights.  
This prototype focuses on **rainfall data** (1901–2017) and demonstrates:
- Dynamic querying of rainfall trends across subdivisions  
- Comparative analysis between states or meteorological zones  
- Visualization of long-term rainfall patterns  
- Transparent data traceability

---

## 🧩 System Architecture
📁 Project_Samarth/
├── src/
│ ├── data_fetch.py → Loads rainfall CSV (IMD or API)
│ ├── data_clean.py → Cleans and standardizes columns
│ ├── query_engine.py → Runs DuckDB analytical queries + visualizations
│ └── qa_system.py → Natural-language Q&A layer
│
├── Project_Samarth.ipynb → End-to-end demo notebook
└── README.md

---

## 🧠 Data Source

**Dataset Used:**  
📊 *Sub-Divisional Monthly Rainfall from 1901 to 2017*  
🔗 [data.gov.in catalog link](https://data.gov.in/catalog/rainfall-india)  
Published by: *India Meteorological Department (IMD)*  
Format: CSV (Annual / Monthly)  

---

## ⚙️ Tech Stack
- **Python 3.10+**
- **Pandas / DuckDB** – Data querying & aggregation  
- **Plotly Express** – Interactive visualization  
- **Jupyter Notebook** – Prototype workflow  
- **Open Government Data (OGD) APIs** – Data sourcing  

---

## 🚀 Quick Start

```bash
# 1️⃣ Clone repository
git clone https://github.com/<your-username>/Project_Samarth.git
cd Project_Samarth

# 2️⃣ Install dependencies
pip install pandas duckdb plotly jupyter

# 3️⃣ Launch Jupyter Notebook
jupyter notebook Project_Samarth.ipynb

🧮 Notebook Workflow
| Step | Description                      | File              |
| ---- | -------------------------------- | ----------------- |
| 1️⃣  | Load IMD rainfall CSV            | `data_fetch.py`   |
| 2️⃣  | Clean and standardize data       | `data_clean.py`   |
| 3️⃣  | Initialize query engine (DuckDB) | `query_engine.py` |
| 4️⃣  | Ask rainfall questions           | `qa_system.py`    |
| 5️⃣  | Visualize trends & comparisons   | Notebook cells    |

qa.ask("Compare average annual rainfall between Punjab and Haryana for the last 10 years.")
qa.ask("Show rainfall trend in Kerala.")
qa.ask("Which were the driest years in India?")

👩‍💻 Author

Ruhani Bhatia
Thapar Institute of Engineering & Technology (TIET)
Email: ruhanib2003@gmail.com
