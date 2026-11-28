# FE-AI — Falcon Engineering AI

This repository contains the FE-AI (Falcon Engineering AI) project tailored for Bowling Green State University's School of Engineering. The README below focuses the project documentation on the FE-AI instructional deployment used in the ECE and ROBO courses at BGSU.

## Purpose

FE-AI provides an instructor-facing analytics dashboard and student-facing AI assistant tailored for three undergraduate courses:

- ECE (Electrical & Computer Engineering topics as taught in the course context)
- ROBO (Robotics and automation course topics)
- SYE (Systems Engineering and Engineering Management course topics)

The system is designed for classroom use: it helps instructors monitor misconceptions, difficulty across topics, and Bloom-level distributions while providing students with guided AI interactions and study aids.

## What’s Included

- Streamlit-based web app with instructor analytics pages and student modules
- Topic difficulty heatmap, misconception/error patterns, Bloom distributions, at-risk student lists
- Local RAG retrieval with TF‑IDF fallback for offline resilience
- Optional local Ollama integration if a compatible model is available
- Scripts to refresh analytics: `scripts/compute_counts.py`, `scripts/compute_topic_difficulty.py`, `scripts/compute_errors.py`

## Quick Start (development)

### Windows (PowerShell)

Create a virtual environment and install the Windows dependencies:

```powershell
python -m venv feai_venv
.\feai_venv\Scripts\python.exe -m pip install --upgrade pip
.\feai_venv\Scripts\python.exe -m pip install -r requirements-windows.txt
```

### macOS / Linux

Create a virtual environment and install the dependencies:

```sh
python3 -m venv feai_venv
. feai_venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Start Ollama (local model)

The Coding Companion defaults to the local `llama3.2:3b` model. Pull it once:

```sh
ollama pull llama3.2:3b
```

Start the Ollama desktop app, or run `ollama serve` in a separate terminal if the server is not already running. Ollama must be available when you send a chat message.

### Run the FE-AI chatbot

From the project root on Windows, run:

```powershell
.\feai_venv\Scripts\python.exe -m streamlit run chatgpt.py
```

On macOS / Linux, run this from the activated `feai_venv`:

```sh
python -m streamlit run chatgpt.py
```

Open `http://localhost:8501`, enter your name, and choose ECE, ROBO, or SYE. The app opens the matching course route (`/ece`, `/robo`, or `/sye`). Hosted model providers require their corresponding API keys; local Ollama does not.

## Course Configuration

- Default course selection is persisted in session state; switch between `ECE`, `ROBO`, and `SYE` using the course selector in the Coding Companion.
- Topic and subtopic lists are defined in `lib/home_views.py` — update those mappings if your syllabus differs from the defaults.

## Data & Privacy

FE-AI is intended for classroom analytics and respects student privacy guidelines. Interaction logs are stored in `data/sessions.json` and `logs/activity_log.json`. Before using the system in a live course, confirm institutional policies and obtain any necessary approvals.

## Maintenance Notes

- The app includes an HTTP guard that blocks outbound HTTP by default and can be configured to allow a local Ollama daemon for on-prem embeddings.
- If you need offline vector retrieval, ensure `scikit-learn` is available for the TF‑IDF fallback.

### Locking exact environment from an existing `feai_venv`

If you already have a `feai_venv` with all required packages installed and want to produce an exact `requirements.txt` from it, run the matching command:

```powershell
.\feai_venv\Scripts\python.exe -m pip freeze --exclude-editable > requirements.txt
```

On macOS / Linux:

```sh
feai_venv/bin/python -m pip freeze --exclude-editable > requirements.txt
```

This will overwrite `requirements.txt` with exact package versions from `feai_venv`. Commit the updated file if you want reproducible installs.

## Authors & Contact

Maintained by Instructor / Course Team — contact course administrators for deployment help.

## License

This project is distributed under the MIT License. See the `LICENSE` file for details.

---

If you'd like, I can further tailor the README with course-specific syllabus links, instructor names, or local deployment notes for your environment (SSL, service user, or Windows service instructions).
</div>
