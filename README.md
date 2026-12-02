# DevOps Assistant

A local AI-powered DevOps assistant built using **Python, LangChain, LangGraph, and Ollama**. It helps users inspect their system, monitor Docker containers, interact with Kubernetes resources, and analyze Kubernetes incidents using a locally running language model.

## Project Overview

The DevOps Assistant combines DevOps automation tools with a local LLM to make common system and infrastructure tasks easier to perform through natural language.

Instead of manually running multiple commands, users can ask questions such as:

- "Check my CPU usage"
- "Show my running Docker containers"
- "Show pods in the cloud-devops namespace"
- "Analyze the api-server pod in staging namespace"

The assistant can use connected tools to retrieve information and generate a response based on the available results.

## Features

### System Monitoring
- Check system information
- Monitor CPU usage
- Check disk usage
- View running processes
- Check network status

### Docker Management
- List running containers
- List Docker images
- Retrieve container logs

### Kubernetes Management
- List pods
- List deployments
- List services
- Retrieve pod logs
- Describe Kubernetes pods

### Kubernetes Incident Analysis
- Gather pod information using Kubernetes commands
- Retrieve pod logs for troubleshooting
- Use an LLM to generate an incident analysis
- Help identify possible causes of pod failures

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| LangChain | LLM integration and tool creation |
| LangGraph | Agent workflow and graph execution |
| Ollama | Run the language model locally |
| Llama 3.2 3B | Local language model |
| Docker | Container inspection |
| Kubernetes | Cluster resource inspection |
| kubectl | Kubernetes command-line interaction |
| psutil | System monitoring |

## Project Architecture

```text
             User
              |
              v
       DevOps Assistant
              |
              v
       LangGraph Agent
              |
              v
       Local Ollama LLM
        (Llama 3.2 3B)
              |
              v
       Tool Selection
              |
     +--------+---------+
     |        |         |
     v        v         v
   System   Docker   Kubernetes
   Tools    Tools      Tools
     |        |         |
     +--------+---------+
              |
              v
        Tool Results
              |
              v
       Agent Response
              |
              v
            User
```

For incident analysis, the assistant gathers relevant Kubernetes information and uses the available evidence to generate a troubleshooting report.

## Requirements

Before running the project, install or configure:

- Python 3.11 or later
- Ollama
- Docker Desktop (for Docker features)
- Kubernetes cluster access (for Kubernetes features)
- `kubectl` configured to access your cluster

The assistant uses a local Ollama model. The model itself is not included in this repository.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/devops-assistant.git
cd devops-assistant
```

Replace `YOUR_USERNAME` with your GitHub username.

### 2. Create a virtual environment

Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and start Ollama

Download Ollama from:

https://ollama.com/

Pull the model:

```bash
ollama pull llama3.2:3b
```

Make sure Ollama is running before starting the assistant.

### 5. Configure Docker and Kubernetes

For Docker features, ensure Docker Desktop is running.

For Kubernetes features, configure your cluster and verify access:

```bash
kubectl get nodes
```

You can check Kubernetes resources manually before running the assistant.

## Usage

Start the assistant:

```bash
python app.py
```

Ask questions in natural language.

Example:

```text
What is my operating system?
```

```text
Check my CPU usage
```

```text
Show my running Docker containers
```

```text
Show pods in the cloud-devops namespace
```

```text
Analyze the api-server pod in staging namespace
```

The assistant will use its available tools to retrieve information and respond.

## Example Incident Analysis

Example user request:

```text
Analyze the api-server pod in staging namespace
```

The assistant can inspect the pod and retrieve its logs to help investigate problems such as:

- CrashLoopBackOff
- Container restart issues
- Image pull failures
- Application errors
- Resource-related problems

The generated report is intended to assist troubleshooting. Always verify suggested causes and actions against your actual cluster.

## Repository Structure

```text
devops-assistant/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── screenshots/
    ├── assistant-running.png
    └── incident-report.png
```

## Security Notes

- Do not commit passwords, API keys, tokens, or `.env` files.
- Do not upload private Kubernetes configuration files.
- Use least-privilege Kubernetes permissions.
- Review commands and suggested remediation steps before executing them.
- The assistant's output may be inaccurate; validate important findings.

## Current Limitations

- The language model runs locally through Ollama.
- Tool availability depends on the local system and its configuration.
- Docker and Kubernetes features require the corresponding CLI tools and access.
- Incident analysis depends on the information returned by Kubernetes.
- The assistant may occasionally select an incorrect tool or produce an incomplete analysis.

## Future Improvements

- Add more Kubernetes troubleshooting tools
- Improve structured incident reports
- Add automated resource health checks
- Add monitoring integrations with Prometheus and Grafana
- Add a web-based user interface
- Improve error handling and tool-call reliability
- Add unit tests for individual tools

## Learning Outcomes

This project demonstrates practical experience with:

- Python automation
- Local LLM integration
- LangChain tools
- LangGraph agent workflows
- Docker and Kubernetes command-line tools
- DevOps troubleshooting
- AI-assisted incident analysis

## Author

**Girish Mahajan**

GitHub: https://github.com/kunalmahajan2506

LinkedIn: https://www.linkedin.com/in/girish-mahajan-150187317/

---

If you find this project useful, feel free to explore the repository and suggest improvements.
