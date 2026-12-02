
import subprocess
import platform
import psutil

from typing import Annotated, TypedDict

from langchain.tools import tool
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage

from langgraph.graph import START, END, StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode


# =====================================================
# SYSTEM TOOLS
# =====================================================

@tool
def check_disk_usage() -> dict:
    """Check disk usage of the C drive."""

    disk = psutil.disk_usage("C:\\")

    return {
        "Total_GB": round(disk.total / (1024 ** 3), 2),
        "Used_GB": round(disk.used / (1024 ** 3), 2),
        "Free_GB": round(disk.free / (1024 ** 3), 2),
        "Usage_percent": disk.percent
    }


@tool
def get_system_info() -> dict:
    """Get basic information about the machine and operating system."""

    return {
        "OS": platform.system(),
        "OS_version": platform.version(),
        "Architecture": platform.machine(),
        "Processor": platform.processor(),
        "CPU_cores": psutil.cpu_count(logical=False),
        "Logical_cpu": psutil.cpu_count(logical=True),
        "RAM_GB": round(
            psutil.virtual_memory().total / (1024 ** 3), 2
        )
    }


@tool
def check_running_processes() -> list:
    """Get information about running system processes."""

    processes = []

    for process in psutil.process_iter(
        ["pid", "name", "cpu_percent", "memory_percent"]
    ):
        try:
            processes.append(process.info)

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

    return processes[:15]


@tool
def check_cpu_usage() -> dict:
    """Check current CPU usage and core information."""

    return {
        "CPU_usage_percent": psutil.cpu_percent(interval=1),
        "Physical_core": psutil.cpu_count(logical=False),
        "Logical_core": psutil.cpu_count(logical=True)
    }


@tool
def check_network_status() -> dict:
    """Get basic network statistics."""

    network = psutil.net_io_counters()

    return {
        "Bytes_sent_MB": round(
            network.bytes_sent / (1024 ** 2), 2
        ),
        "Bytes_received_MB": round(
            network.bytes_recv / (1024 ** 2), 2
        ),
        "Packets_sent": network.packets_sent,
        "Packets_recv": network.packets_recv
    }


# =====================================================
# DOCKER TOOLS
# =====================================================

@tool
def docker_ps() -> str:
    """List currently running Docker containers."""

    try:
        result = subprocess.run(
            ["docker", "ps"],
            capture_output=True,
            text=True,
            timeout=30
        )

        if result.returncode != 0:
            return f"Docker error: {result.stderr}"

        return result.stdout

    except subprocess.TimeoutExpired:
        return "Docker command timed out."


@tool
def docker_images() -> str:
    """List Docker images available locally."""

    try:
        result = subprocess.run(
            ["docker", "images"],
            capture_output=True,
            text=True,
            timeout=30
        )

        if result.returncode != 0:
            return f"Docker error: {result.stderr}"

        return result.stdout

    except subprocess.TimeoutExpired:
        return "Docker command timed out."


@tool
def docker_container_logs(container_name: str) -> str:
    """Get the latest 50 logs from a Docker container."""

    try:
        result = subprocess.run(
            [
                "docker",
                "logs",
                "--tail",
                "50",
                container_name
            ],
            capture_output=True,
            text=True,
            timeout=30
        )

        if result.returncode != 0:
            return f"Docker error: {result.stderr}"

        return result.stdout

    except subprocess.TimeoutExpired:
        return "Docker logs command timed out."


# =====================================================
# KUBERNETES TOOLS
# =====================================================

@tool
def kubectl_get_pods() -> str:
    """Get Kubernetes pods in all namespaces."""

    try:
        result = subprocess.run(
            ["kubectl", "get", "pods", "-A"],
            capture_output=True,
            text=True,
            timeout=30
        )

        if result.returncode != 0:
            return f"Kubernetes error: {result.stderr}"

        return result.stdout

    except subprocess.TimeoutExpired:
        return "Kubernetes command timed out."


@tool
def kubectl_get_deployments() -> str:
    """Get Kubernetes deployments and their status."""

    try:
        result = subprocess.run(
            ["kubectl", "get", "deployments", "-A"],
            capture_output=True,
            text=True,
            timeout=30
        )

        if result.returncode != 0:
            return f"Kubernetes error: {result.stderr}"

        return result.stdout

    except subprocess.TimeoutExpired:
        return "Kubernetes command timed out."


@tool
def kubectl_get_services() -> str:
    """Get Kubernetes services in all namespaces."""

    try:
        result = subprocess.run(
            ["kubectl", "get", "services", "-A"],
            capture_output=True,
            text=True,
            timeout=30
        )

        if result.returncode != 0:
            return f"Kubernetes error: {result.stderr}"

        return result.stdout

    except subprocess.TimeoutExpired:
        return "Kubernetes command timed out."


@tool
def kubectl_get_pod_logs(
    pod_name: str,
    namespace: str = "default"
) -> str:
    """Get the latest 50 logs from a Kubernetes pod."""

    try:
        result = subprocess.run(
            [
                "kubectl",
                "logs",
                pod_name,
                "-n",
                namespace,
                "--tail=50"
            ],
            capture_output=True,
            text=True,
            timeout=30
        )

        if result.returncode != 0:
            return f"Kubernetes error: {result.stderr}"

        return result.stdout

    except subprocess.TimeoutExpired:
        return "Kubernetes logs command timed out."


@tool
def kubectl_describe_pod(
    pod_name: str,
    namespace: str = "default"
) -> str:
    """Get detailed information, status, and events for a Kubernetes pod."""

    try:
        result = subprocess.run(
            [
                "kubectl",
                "describe",
                "pod",
                pod_name,
                "-n",
                namespace
            ],
            capture_output=True,
            text=True,
            timeout=30
        )

        if result.returncode != 0:
            return f"Kubernetes error: {result.stderr}"

        return result.stdout

    except subprocess.TimeoutExpired:
        return "Kubernetes describe command timed out."


# =====================================================
# LANGGRAPH STATE
# =====================================================

class State(TypedDict):
    messages: Annotated[list, add_messages]


# =====================================================
# LLM AND TOOLS
# =====================================================

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


tools = [
    # System tools
    get_system_info,
    check_disk_usage,
    check_running_processes,
    check_cpu_usage,
    check_network_status,

    # Docker tools
    docker_ps,
    docker_images,
    docker_container_logs,

    # Kubernetes tools
    kubectl_get_pods,
    kubectl_get_deployments,
    kubectl_get_services,
    kubectl_get_pod_logs,
    kubectl_describe_pod
]


tool_node = ToolNode(tools)

llm_with_tools = llm.bind_tools(tools)


# =====================================================
# AGENT NODE
# =====================================================

def agent(state: State):
    """Decide whether to answer or call tools."""

    agent_prompt = SystemMessage(
        content="""
You are a helpful Cloud and DevOps assistant.

For Kubernetes incident investigation:

1. Identify the pod name and namespace.
2. Call kubectl_describe_pod to inspect pod status and events.
3. Call kubectl_get_pod_logs to collect recent logs.
4. Use both tools when the user asks why a pod is failing.
5. Do not invent tool results.
6. Do not execute destructive commands.

For normal questions, use the appropriate system,
Docker, or Kubernetes tools.

If the pod name or namespace is unclear,
ask the user for the missing information.
"""
    )

    response = llm_with_tools.invoke(
        [agent_prompt] + state["messages"]
    )

    return {
        "messages": [response]
    }


# =====================================================
# INCIDENT ANALYZER NODE
# =====================================================

def incident_analyzer(state: State):
    """Analyze Kubernetes tool results and create an incident report."""

    incident_prompt = SystemMessage(
        content="""
You are an expert Kubernetes incident analyzer.

Analyze the user's Kubernetes incident using the evidence
provided by the Kubernetes tools.

Create a report with these sections:

1. Incident Summary
2. Current Pod Status
3. Evidence from Logs or Events
4. Probable Root Cause
5. Recommended Solution

Rules:

- Use only evidence provided in the tool results.
- Never invent pod status, logs, or events.
- Distinguish confirmed facts from probable causes.
- If evidence is missing, clearly explain what is missing.
- Recommend safe troubleshooting steps.
- Do not execute any fix or destructive command.
"""
    )

    evidence = []

    for message in state["messages"]:

        # Include the user's question.
        if message.type == "human":
            evidence.append(
                f"USER QUESTION:\n{message.content}"
            )

        # Include results returned by tools.
        elif message.type == "tool":
            tool_name = getattr(
                message,
                "name",
                "Kubernetes tool"
            )

            evidence.append(
                f"TOOL: {tool_name}\n"
                f"RESULT:\n{message.content}"
            )

    evidence_text = "\n\n".join(evidence)

    # Limit the amount of evidence sent to the model.
    evidence_text = evidence_text[-15000:]

    analysis_message = HumanMessage(
        content=f"""
Analyze this Kubernetes incident.

User question and tool results:

{evidence_text}

Generate the complete incident report now.
"""
    )

    response = llm.invoke(
        [incident_prompt, analysis_message]
    )

    print("\n[Incident Analyzer executed]\n")

    return {
        "messages": [response]
    }


# =====================================================
# ROUTING FUNCTION
# =====================================================

def route_after_agent(state: State):
    """Route to tools, incident analyzer, or finish."""

    last_message = state["messages"][-1]

    # Execute tools first if the agent requested them.
    if getattr(last_message, "tool_calls", None):
        return "tools"

    # Find the user's original question.
    user_question = ""

    for message in state["messages"]:
        if message.type == "human":
            user_question = str(message.content).lower()
            break

    incident_keywords = [
        "incident",
        "investigate",
        "investigation",
        "analyze",
        "analysis",
        "root cause",
        "why",
        "failing",
        "failure",
        "crash",
        "crashloopbackoff",
        "oomkilled",
        "troubleshoot",
        "troubleshooting",
        "not working",
        "unhealthy",
        "error"
    ]

    # Route incident questions to the analyzer.
    if any(
        keyword in user_question
        for keyword in incident_keywords
    ):
        print("\n[Routing to Incident Analyzer]\n")
        return "incident_analyzer"

    # Normal questions finish here.
    return "end"


# =====================================================
# CREATE LANGGRAPH
# =====================================================

graph = StateGraph(State)

# Nodes
graph.add_node("agent", agent)
graph.add_node("tools", tool_node)
graph.add_node("incident_analyzer", incident_analyzer)

# Start
graph.add_edge(START, "agent")

# Agent routing
graph.add_conditional_edges(
    "agent",
    route_after_agent,
    {
        "tools": "tools",
        "incident_analyzer": "incident_analyzer",
        "end": END
    }
)

# After tools, return to agent.
graph.add_edge("tools", "agent")

# Analyzer finishes the workflow.
graph.add_edge("incident_analyzer", END)

app = graph.compile()


# =====================================================
# CHAT LOOP
# =====================================================

print("=" * 60)
print("DevOps Assistant System")
print("=" * 60)
print("Ask questions about your system")
print("Type 'exit' to quit")
print()

while True:

    user_input = input("You: ").strip()

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    if not user_input:
        continue

    try:
        result = app.invoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": user_input
                    }
                ]
            }
        )

        response = result["messages"][-1]

        print("\nAssistant:")
        print(response.content)
        print()

    except Exception as e:
        print(f"\nAn error occurred: {e}\n")
