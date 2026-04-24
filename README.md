# 🛠️ Injection Molding QA & Analytics

A modern Python codebase for analyzing injection molding datasets, troubleshooting manufacturing defects, and optimizing process parameters. This project leverages the **Injection-Molding-QA** dataset to provide an interactive expert system for factory-floor diagnostics.

---

## 🚀 Key Features

* **Interactive Consultant:** Search 5,000+ QA pairs for instant troubleshooting (e.g., sink marks, warpage, flash).
* **Data Analytics:** Statistical distribution of technical topics (Materials, Settings, Maintenance).
* **Modern Tooling:** Powered by **uv** for high-performance dependency management and isolated environments.
* **Expandable Architecture:** Ready for Computer Vision (defect detection) and Predictive Maintenance modules.

---

## 🛠️ Tech Stack

* **Language:** Python 3.13+
* **Package Manager:** [uv](https://github.com/astral-sh/uv)
* **Libraries:** Pandas, Seaborn, Matplotlib

---

## 📦 Installation & Setup

1.  **Clone the Repository:**
    ```bash
    git clone [https://github.com/kamakshisngh/Kaggle-injection-molding-qa.git](https://github.com/kamakshisngh/Kaggle-injection-molding-qa.git)
    cd Kaggle-injection-molding-qa
    ```

2.  **Install Dependencies:**
    Using `uv`, the environment and libraries are handled automatically:
    ```bash
    uv sync
    ```

3.  **Add Your Data:**
    Place your `injection_molding_qa.csv` file inside the `data/` folder.

---

## 🖥️ Usage

### 1. Run the Diagnostic Consultant
Launch the interactive terminal to search for specific molding issues:
```bash
uv run analysis.py
