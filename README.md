<div align="center">

# Agentic AI & MCP Coursework

**A structured, hands-on progression from LLM foundations to multi-agent orchestration, stateful workflows, distributed runtimes, and Model Context Protocol (MCP) systems.**

<p>
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.12" />
  <img src="https://img.shields.io/badge/OpenAI-Agents-412991?style=for-the-badge&logo=openai&logoColor=white" alt="OpenAI" />
  <img src="https://img.shields.io/badge/CrewAI-Multi--Agent-FF5A5F?style=for-the-badge" alt="CrewAI" />
  <img src="https://img.shields.io/badge/LangGraph-Stateful_Graphs-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white" alt="LangGraph" />
  <img src="https://img.shields.io/badge/AutoGen-Core_%26_Distributed-0078D4?style=for-the-badge" alt="AutoGen" />
  <img src="https://img.shields.io/badge/MCP-Servers_%26_Clients-111827?style=for-the-badge" alt="MCP" />
  <img src="https://img.shields.io/badge/uv-Dependency_Manager-DE5FE9?style=for-the-badge&logo=uv&logoColor=white" alt="uv" />
</p>

<p>
  <img src="https://img.shields.io/github/last-commit/GouthumKharvi/Agentic-AI-and-MCP?style=flat-square" alt="Last Commit" />
  <img src="https://img.shields.io/github/repo-size/GouthumKharvi/Agentic-AI-and-MCP?style=flat-square" alt="Repo Size" />
  <img src="https://img.shields.io/github/license/GouthumKharvi/Agentic-AI-and-MCP?style=flat-square" alt="License" />
  <img src="https://img.shields.io/github/stars/GouthumKharvi/Agentic-AI-and-MCP?style=flat-square" alt="Stars" />
</p>

[Coursework Roadmap](#-coursework-roadmap) •
[Modules & Projects](#-modules--projects) •
[Guides & Setup](#-foundational-guides--environment-setup) •
[Quick Start](#-quick-start) •
[Repository Structure](#-repository-structure)

</div>

---

## 📌 Overview

This repository organizes end-to-end coursework and **10 runnable projects** across **6 progressive modules**, supported by **12 foundational reference notebooks** and cross-platform setup and diagnostic tools. Each module moves from interactive lab notebooks (`*.ipynb`) into standalone Python applications spanning single-agent apps, research pipelines, collaborative agent crews, persistent memory, distributed agent messaging, and MCP-backed servers.

> [!NOTE]
> Local `.env` files and virtual environments (`.venv/`) are excluded from version control. Check each module's imports and the OS guides inside [`setup/`](./setup/) for the exact API keys and external services needed before running live scripts.

---

## 🗺️ Coursework Roadmap

```mermaid
flowchart LR
    S["⚙️ Setup & Guides<br/>setup/ • guides/ (01–12)"] --> M1["1️⃣ Foundations<br/>Personal Profile App"]
    M1 --> M2["2️⃣ OpenAI Agents<br/>Deep Research"]
    M2 --> M3["3️⃣ CrewAI Teams<br/>5 Standalone Crews"]
    M3 --> M4["4️⃣ LangGraph<br/>Sidekick Agent"]
    M4 --> M5["5️⃣ AutoGen<br/>20-Agent World"]
    M5 --> M6["6️⃣ MCP Systems<br/>Trading Floor"]
```

### At a Glance

| Module | Directory | Labs | Project(s) | Key Stack & Artifacts |
| :--- | :--- | :---: | :--- | :--- |
| **0. Setup & Guides** | [`setup/`](./setup/) & [`guides/`](./guides/) | 12 guides + 1 notebook | Environment setup & diagnostics | `SETUP-*.md`, `diagnostics.py`, `troubleshooting.ipynb` |
| **1. Foundations** | [`1_foundations/`](./1_foundations/) | 5 notebooks | Personal Profile App | `app.py`, `me/summary.txt`, `me/linkedin.pdf` |
| **2. OpenAI** | [`2_openai/`](./2_openai/) | 4 notebooks | Deep Research Pipeline | 6 modular Python agent & orchestrator files |
| **3. CrewAI** | [`3_crew/`](./3_crew/) | — | `coder`, `debate`, `engineering_team`, `financial_researcher`, `stock_picker` | YAML configs, custom tools, knowledge, Chroma/SQLite memory, outputs |
| **4. LangGraph** | [`4_langgraph/`](./4_langgraph/) | 4 notebooks | Sidekick Stateful Agent | `sidekick.py`, `sidekick_tools.py`, `memory.db`, `sandbox/` |
| **5. AutoGen** | [`5_autogen/`](./5_autogen/) | 4 notebooks | Agent Creator & World Simulation | `creator.py`, `agent1.py`–`agent20.py`, `idea1.md`–`idea20.md`, `tickets.db` |
| **6. MCP** | [`6_mcp/`](./6_mcp/) | 5 notebooks | Autonomous Trading Floor | 3 custom MCP servers, client, traders, DB & UI app |

---

## 📚 Modules & Projects

### 1️⃣ Foundations — [`1_foundations/`](./1_foundations/)

Covers foundational LLM and agentic workflows through five sequential notebooks (`1_lab1.ipynb`–`4_lab4.ipynb`, `5_extra.ipynb`) before packaging them into a standalone Python app.

#### Project 1: Personal Profile App (`1_foundations/app.py`)
* **Purpose:** Turns early notebook experiments into a runnable application grounded in personal profile context.
* **How it works:** Packages application logic in `app.py` alongside source documents inside `me/` (`summary.txt` and `linkedin.pdf`), with its own local `README.md` and minimal `requirements.txt`.
* **Takeaway:** Demonstrates separating personal reference data from app code when moving from notebooks to a deployable script.

---

### 2️⃣ OpenAI Agent Workflows — [`2_openai/`](./2_openai/)

Builds from four progressive notebooks (`1_lab1.ipynb`–`4_lab4.ipynb`) into a structured, multi-step research workflow.

#### Project 2: Deep Research Pipeline (`2_openai/deep_research/`)
* **Purpose:** A modular multi-agent research workflow that breaks down planning, information gathering, report drafting, and email delivery into dedicated single-responsibility Python modules.

```mermaid
flowchart LR
    UI["deep_research.py<br/>Entry Point"] --> RM["research_manager.py<br/>Orchestrator"]
    RM --> P["planner_agent.py<br/>Query Planning"]
    P --> S["search_agent.py<br/>Information Search"]
    S --> W["writer_agent.py<br/>Report Synthesis"]
    W --> E["email_agent.py<br/>Email Delivery"]
```

| File | Role |
| :--- | :--- |
| `deep_research.py` | Application entry point that triggers the workflow |
| `research_manager.py` | Orchestrates handoffs across the specialized agents |
| `planner_agent.py` | Plans research scope and queries |
| `search_agent.py` | Runs search steps for planned queries |
| `writer_agent.py` | Compiles findings into a written report |
| `email_agent.py` | Handles formatted email output delivery |

---

### 3️⃣ CrewAI Multi-Agent Teams — [`3_crew/`](./3_crew/)

Contains **five standalone CrewAI projects**. Every subproject ships its own `pyproject.toml`, `uv.lock`, `README.md`, `knowledge/user_preference.txt`, declarative YAML definitions (`config/agents.yaml` and `config/tasks.yaml`), and Python wiring (`crew.py` and `main.py`).

#### Project 3: Coder ([`3_crew/coder/`](./3_crew/coder/))
* **What it does:** A role-based coding crew defined via YAML configs, `crew.py`, `main.py`, and `tools/custom_tool.py`, incorporating user preferences from `knowledge/user_preference.txt`.
* **Outputs:** Writes generated code and execution results to `output.txt` and `output/code_and_output.txt`.

#### Project 4: Debate ([`3_crew/debate/`](./3_crew/debate/))
* **What it does:** A multi-perspective debate crew using CrewAI's standard YAML-and-Python structure with `knowledge/user_preference.txt` and `tools/custom_tool.py`.
* **Outputs:** Captures three distinct argument stages inside `output/`—`propose.md` (affirmative case), `oppose.md` (counter-argument), and `decide.md` (final decision).

#### Project 5: Engineering Team ([`3_crew/engineering_team/`](./3_crew/engineering_team/))
* **What it does:** A multi-role software engineering crew designed to move sequentially from technical design to implementation, unit tests, and an application interface.
* **Outputs (`output/`):** Produces `accounts.py_design.md` (design doc), `accounts.py` (implementation), `test_accounts.py` (test suite), and `app.py` (app interface).

<details>
<summary><b>Extra run snapshots included for side-by-side comparison</b></summary>

* `example_output_4o/` — `accounts.py_design.md`, `accounts.py`, `test_accounts.py`, `app.py`
* `example_output_new/` — `accounts.py_design.md`, `accounts.py`, `test_accounts.py`, `app.py`
* `example_output_mini/` — `accounts.py`, `app.py`

</details>

#### Project 6: Financial Researcher ([`3_crew/financial_researcher/`](./3_crew/financial_researcher/))
* **What it does:** A focused research and reporting crew combining YAML-configured roles/tasks, `knowledge/user_preference.txt`, and `tools/custom_tool.py` to automate structured analysis.
* **Outputs:** Compiles its final findings into a Markdown report at `output/report.md`.

#### Project 7: Stock Picker ([`3_crew/stock_picker/`](./3_crew/stock_picker/))
* **What it does:** The most stateful CrewAI project in the repository, adding persistent memory, structured JSON handoffs, and a custom notification tool (`tools/push_tool.py`).
* **Memory & state:** Persists vector embeddings in Chroma (`memory/chroma.sqlite3` and HNSW index binaries) alongside relational memory in SQLite (`memory/long_term_memory_storage.db`).
* **Outputs:** Generates `output/trending_companies.json`, `output/research_report.json`, `output/research`, `output/decision.md`, and `report.md`.

> [!TIP]
> Because each folder under `3_crew/` manages its own `pyproject.toml` and `uv.lock`, always run CrewAI commands from inside the specific subproject folder (for example, `cd 3_crew/stock_picker`).

---

### 4️⃣ LangGraph Stateful Workflows — [`4_langgraph/`](./4_langgraph/)

Explores graph-based orchestration, tool calling, and state persistence across four notebooks (`1_lab1.ipynb`–`4_lab4.ipynb`).

#### Project 8: Sidekick (`4_langgraph/`)
* **Purpose:** A stateful assistant application separating UI/runner logic from graph definition and bound tools.
* **How it works:**
  * `app.py` — application entry point / interface
  * `sidekick.py` — core Sidekick agent workflow
  * `sidekick_tools.py` — tool definitions exposed to the agent
  * `memory.db` (`-shm`, `-wal`) — local SQLite persistence database
  * `sandbox/dinner.md` — sample generated workspace artifact

---

### 5️⃣ AutoGen AgentChat, Core & Distributed — [`5_autogen/`](./5_autogen/)

Progresses across four notebooks covering high-level chat workflows (`1_lab1_autogen_agentchat.ipynb`, `2_lab2_autogen_agentchat.ipynb`), actor-style Core messaging (`3_lab3_autogen_core.ipynb`), and distributed execution (`4_lab4_autogen_distributed.ipynb`).

#### Project 9: Agent Creator & World Simulation (`5_autogen/`)
* **Purpose:** Demonstrates dynamic agent creation and multi-agent coordination at scale using shared message protocols and a world orchestrator.
* **How it works:**
  * `messages.py` defines shared message structures; `agent.py` acts as the base template.
  * `creator.py` dynamically generates specialized agent modules (`agent1.py`–`agent20.py`).
  * `world.py` runs and coordinates the simulation alongside `tickets.db` and `sandbox/flights.md`.
* **Outputs:** Contains 20 generated idea files (`idea1.md`–`idea20.md`)—9 populated (`idea2`, `idea5`, `idea11`, `idea13`, `idea14`, `idea15`, `idea17`, `idea18`, `idea19`) and 11 empty `0-byte` placeholders from incomplete/skipped runs.

---

### 6️⃣ Model Context Protocol (MCP) — [`6_mcp/`](./6_mcp/)

Introduces MCP servers, clients, and tool discovery through five notebooks (`1_lab1.ipynb`–`5_lab5.ipynb`) culminating in a decoupled multi-service agent system.

#### Project 10: Autonomous Trading Floor (`6_mcp/`)
* **Purpose:** Connects autonomous trader agents to account management, market data, and push notification capabilities exposed as independent MCP servers rather than tightly coupled Python imports.

```mermaid
flowchart TD
    UI["app.py<br/>Interface / Dashboard"] --> DB["database.py<br/>Persistence Layer"]
    TF["trading_floor.py<br/>Floor Orchestrator"] --> TR["traders.py<br/>Trader Agents"]
    TR --> TMP["templates.py"]
    TR --> TRC["tracers.py"]
    TR --> PARAMS["mcp_params.py<br/>MCP Server Params"]
    PARAMS --> AC["accounts_client.py"]
    AC --> AS["accounts_server.py<br/>MCP Server"]
    PARAMS --> MS["market_server.py<br/>MCP Server"]
    PARAMS --> PS["push_server.py<br/>MCP Server"]
    AS --> ACC["accounts.py"]
    MS --> MKT["market.py"]
    ACC --> DB
    RST["reset.py"] --> DB
```

| File(s) | Responsibility |
| :--- | :--- |
| `trading_floor.py` & `traders.py` | Floor runner and trader agent orchestration |
| `accounts.py`, `accounts_client.py`, `accounts_server.py` | Account domain logic paired with MCP client & server |
| `market.py` & `market_server.py` | Market data module and corresponding MCP server |
| `push_server.py` | MCP server for push/notification actions |
| `mcp_params.py` | Centralized MCP server connection parameters |
| `database.py` & `reset.py` | State persistence and reset utility |
| `templates.py`, `tracers.py`, `util.py` | Shared templates, tracing helpers, and utilities |
| `app.py`, `memory/memory.txt`, `sandbox/banoffee.md` | Application UI, local memory file, and sample sandbox output |

---

## 📖 Foundational Guides & Environment Setup

<details>
<summary><b>All 12 Reference Notebooks in <code>guides/</code></b></summary>

| # | Notebook | File Path |
| :-: | :--- | :--- |
| 01 | Introduction | [`guides/01_intro.ipynb`](./guides/01_intro.ipynb) |
| 02 | Command Line Basics | [`guides/02_command_line.ipynb`](./guides/02_command_line.ipynb) |
| 03 | Git & GitHub | [`guides/03_git_and_github.ipynb`](./guides/03_git_and_github.ipynb) |
| 04 | Technical Foundations | [`guides/04_technical_foundations.ipynb`](./guides/04_technical_foundations.ipynb) |
| 05 | Jupyter Notebooks | [`guides/05_notebooks.ipynb`](./guides/05_notebooks.ipynb) |
| 06 | Python Foundations | [`guides/06_python_foundations.ipynb`](./guides/06_python_foundations.ipynb) |
| 07 | Vibe Coding & Debugging | [`guides/07_vibe_coding_and_debugging.ipynb`](./guides/07_vibe_coding_and_debugging.ipynb) |
| 08 | Debugging | [`guides/08_debugging.ipynb`](./guides/08_debugging.ipynb) |
| 09 | AI APIs & Ollama | [`guides/09_ai_apis_and_ollama.ipynb`](./guides/09_ai_apis_and_ollama.ipynb) |
| 10 | Intermediate Python | [`guides/10_intermediate_python.ipynb`](./guides/10_intermediate_python.ipynb) |
| 11 | Async Python | [`guides/11_async_python.ipynb`](./guides/11_async_python.ipynb) |
| 12 | Starting Your Project | [`guides/12_starting_your_project.ipynb`](./guides/12_starting_your_project.ipynb) |

</details>

<details>
<summary><b>Cross-Platform Setup Guides & Diagnostics in <code>setup/</code></b></summary>

* **Windows (PC):** [`setup/SETUP-PC.md`](./setup/SETUP-PC.md)
* **Windows (WSL):** [`setup/SETUP-WSL.md`](./setup/SETUP-WSL.md)
* **Linux:** [`setup/SETUP-linux.md`](./setup/SETUP-linux.md)
* **macOS:** [`setup/SETUP-mac.md`](./setup/SETUP-mac.md)
* **Node.js (MCP/JS tooling):** [`setup/SETUP-node.md`](./setup/SETUP-node.md)
* **Environment Diagnostics:** [`setup/diagnostics.py`](./setup/diagnostics.py)
* **Troubleshooting Notebook:** [`setup/troubleshooting.ipynb`](./setup/troubleshooting.ipynb)

</details>

---

## ⚡ Quick Start

### 1. Clone the Repository

```bash
git clone [https://github.com/GouthumKharvi/Agentic-AI-and-MCP.git](https://github.com/GouthumKharvi/Agentic-AI-and-MCP.git)
cd Agentic-AI-and-MCP
```

### 2. Install Dependencies

**Option A — `uv` (recommended, matches root `pyproject.toml` & `uv.lock`):**

```bash
uv sync
```

**Option B — `pip` with `requirements.txt`:**

```bash
python -m venv .venv
# Windows (PowerShell): .venv\Scripts\Activate.ps1
# Windows (Git Bash):   source .venv/Scripts/activate
# macOS / Linux:        source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Verify Environment & Configure `.env`

```bash
uv run python setup/diagnostics.py
```

Create a local `.env` file in the project root (never commit it) containing the API keys required by the modules you run.

### 4. Run Projects

> [!IMPORTANT]
> Run `3_crew/*` subprojects from inside each project directory. Check each module's `app.py` / `README.md` to confirm whether it needs a framework CLI flag or specific environment variables before running.

```bash
# Module 1 — Personal Profile App
cd 1_foundations && uv run python app.py

# Module 2 — Deep Research Pipeline
cd 2_openai/deep_research && uv run python deep_research.py

# Module 3 — CrewAI (swap folder: coder, debate, engineering_team, financial_researcher, stock_picker)
cd 3_crew/stock_picker && crewai run

# Module 4 — LangGraph Sidekick
cd 4_langgraph && uv run python app.py

# Module 5 — AutoGen World Simulation
cd 5_autogen && uv run python world.py

# Module 6 — MCP Trading Floor
cd 6_mcp && uv run python trading_floor.py
cd 6_mcp && uv run python app.py
```

---

## 🗂️ Repository Structure

<details>
<summary><b>Expand full directory tree</b></summary>

```text
Agentic-AI-and-MCP/
├── .gitignore
├── LICENSE                         # MIT License
├── pyproject.toml                  # Root project dependencies (uv)
├── requirements.txt                # Pip-compatible dependency list
├── uv.lock                         # Locked root dependency graph
├── 1_foundations/
│   ├── 1_lab1.ipynb … 4_lab4.ipynb, 5_extra.ipynb
│   ├── README.md, app.py, requirements.txt
│   └── me/                         # linkedin.pdf, summary.txt
├── 2_openai/
│   ├── 1_lab1.ipynb … 4_lab4.ipynb
│   └── deep_research/              # deep_research.py, research_manager.py,
│                                   # planner_agent.py, search_agent.py,
│                                   # writer_agent.py, email_agent.py
├── 3_crew/
│   ├── coder/                      # src/coder/, knowledge/, output/, output.txt
│   ├── debate/                     # src/debate/, knowledge/, output/
│   ├── engineering_team/           # src/engineering_team/, knowledge/, output/, example_output_*/
│   ├── financial_researcher/       # src/financial_researcher/, knowledge/, output/
│   └── stock_picker/               # src/stock_picker/, knowledge/, memory/, output/, report.md
├── 4_langgraph/
│   ├── 1_lab1.ipynb … 4_lab4.ipynb
│   ├── app.py, sidekick.py, sidekick_tools.py
│   ├── memory.db
│   └── sandbox/                    # dinner.md
├── 5_autogen/
│   ├── 1_lab1_autogen_agentchat.ipynb … 4_lab4_autogen_distributed.ipynb
│   ├── agent.py, agent1.py … agent20.py
│   ├── creator.py, messages.py, world.py
│   ├── idea1.md … idea20.md
│   ├── tickets.db
│   └── sandbox/                    # flights.md
├── 6_mcp/
│   ├── 1_lab1.ipynb … 5_lab5.ipynb
│   ├── app.py, trading_floor.py, traders.py
│   ├── accounts.py, accounts_client.py, accounts_server.py
│   ├── market.py, market_server.py, push_server.py
│   ├── mcp_params.py, database.py, reset.py, templates.py, tracers.py, util.py
│   ├── memory/                     # memory.txt
│   └── sandbox/                    # banoffee.md
├── assets/                         # aaa.png, autonomy.png, business.{jpg,png},
│                                   # exercise.png, stop.png, thanks.png, tools.png, voyage.jpg
├── guides/                         # 01_intro.ipynb … 12_starting_your_project.ipynb
└── setup/                          # SETUP-{PC,WSL,linux,mac,node}.md,
                                    # diagnostics.py, troubleshooting.ipynb
```

</details>

---

## 🛠️ Tech Stack

* **Languages & Tooling:** Python 3.12, Jupyter Notebooks, `uv`, Git & GitHub
* **Agent Frameworks & Protocols:** OpenAI Agents, CrewAI, LangGraph, AutoGen (AgentChat / Core / Distributed), Model Context Protocol (MCP)
* **Persistence & Memory:** SQLite (`memory.db`, `tickets.db`, `long_term_memory_storage.db`), ChromaDB (`chroma.sqlite3`)
* **Config & Packaging:** YAML (`agents.yaml`, `tasks.yaml`), `pyproject.toml`, `uv.lock`, `requirements.txt`

---

## 📄 License

Distributed under the **MIT License**. See [`LICENSE`](./LICENSE) for details. If this repository builds on an upstream course or template, retain the original copyright and license attribution.

---

<div align="center">

### 👤 Author

**Gouthum Kharvi**

[![GitHub](https://img.shields.io/badge/GitHub-GouthumKharvi-181717?style=flat-square&logo=github)](https://github.com/GouthumKharvi)
[![Kaggle](https://img.shields.io/badge/Kaggle-goutham1698-20BEFF?style=flat-square&logo=kaggle&logoColor=white)](https://www.kaggle.com/goutham1698)

</div>
