# 🤖 AI DevOps Command Center

An AI-powered Multi-Agent DevOps Command Center that automates Linux administration, Kubernetes cluster monitoring, Docker, Jenkins, Prometheus, Grafana, Elasticsearch, and Fluent Bit operations through a single intelligent interface.

---

## 🚀 Overview

AI DevOps Command Center is an intelligent assistant that allows DevOps engineers to monitor and troubleshoot infrastructure using natural language commands.

Instead of manually executing multiple Linux and Kubernetes commands, users can ask questions like:

- Check cluster health
- Show CPU usage
- Check Jenkins status
- Show Kubernetes deployments
- Check Docker containers
- Check Prometheus health

The AI automatically plans tasks, executes commands through SSH, parses the outputs, analyzes system health, and generates an incident report.

---

# ✨ Features

- Multi-Agent AI Architecture
- Natural Language Command Processing
- Linux Monitoring
- Kubernetes Monitoring
- Docker Monitoring
- Jenkins Monitoring
- Prometheus Monitoring
- Grafana Monitoring
- Elasticsearch Monitoring
- Fluent Bit Monitoring
- Incident Detection
- Executive Health Summary
- React Dashboard
- FastAPI Backend
- SSH-Based Remote Execution

---

# 🏗️ Architecture

```
                  User
                    │
                    ▼
        React Dashboard (Vite)
                    │
                    ▼
             FastAPI Backend
                    │
                    ▼
             Coordinator Agent
                    │
    ┌───────────────┼────────────────┐
    ▼               ▼                ▼
 Planner       Router Agent     Memory Agent
                    │
     ┌──────────────┼──────────────┐
     ▼              ▼              ▼
 Linux        Kubernetes      Monitoring
 Agent           Agent           Agent
                    │
                    ▼
             SSH Remote Server
                    │
                    ▼
 Linux • Kubernetes • Docker
 Jenkins • Prometheus
 Grafana • Elasticsearch
 Fluent Bit
```

---

# 🛠 Tech Stack

## Backend

- Python
- FastAPI
- Paramiko
- REST API

## Frontend

- React
- Vite
- CSS

## AI Components

- Multi-Agent Architecture
- Planner
- Router
- Analyzer
- Incident Agent

## Infrastructure

- Linux
- Kubernetes
- Docker
- Jenkins
- Prometheus
- Grafana
- Elasticsearch
- Fluent Bit

---

# 📂 Project Structure

```
AI-Agent/

agents/
parsers/
tools/
memory/
models/
prompts/
utils/
frontend/

app.py
server.py
api.py
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/Gunal-Senthil/AI-DevOps-Command-Center.git
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run backend

```bash
uvicorn server:app --reload
```

Run frontend

```bash
cd frontend
npm install
npm run dev
```

---

## 📸 Screenshots

### Dashboard

![Dashboard](screenshots/dashboard.png.png)

### Linux Monitoring

![Linux Monitoring](screenshots/linux-monitor.png.png)

### Cluster Health

![Cluster Health](screenshots/cluster-health.png.png)
---

# Example Commands

```
Check CPU usage

Check memory usage

Check cluster health

Check Docker containers

Check Jenkins health

Check Prometheus

Check Grafana

Check Elasticsearch

Check Fluent Bit
```

---

# Future Enhancements

- LLM Integration
- Voice Commands
- Slack Integration
- Microsoft Teams Integration
- Email Alerts
- Kubernetes Auto-Healing
- Predictive Incident Detection

---

# 👨‍💻 Author

**Gunal Senthil**

DevOps Engineer | AI & Data Science Student

GitHub:
https://github.com/Gunal-Senthil

---

⭐ If you like this project, consider giving it a star.