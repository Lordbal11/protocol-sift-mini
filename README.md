# 🚀 Protocol-SIFT-Mini: Autonomous AI Endpoint Forensics Workstation

[![MCP](https://img.shields.io/badge/Model%20Context%20Protocol-Supported-blue.svg)](https://modelcontextprotocol.io)
[![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-blue.svg)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/platform-Windows%2011-lightgrey.svg)]()

An advanced, local AI Copilot that leverages the **Model Context Protocol (MCP)** to securely orchestrate native digital forensics and incident response (DFIR) pipelines directly on an endpoint using natural language.

---

## 💡 The Problem
Modern Digital Forensics and Incident Response (DFIR) requires navigating complex, low-level data artifacts—such as massive raw system memory dumps or millions of network packets. Analyzing these requires highly specialized, command-line heavy tools like **TShark**, **Volatility 3**, and **The Sleuth Kit (fls)**. 

During an active security breach, the steep learning curve and tedious manual syntax building create severe operational bottlenecks, delaying critical threat mitigation.

## 🛠️ The Solution
**Protocol-SIFT-Mini** completely bridges the gap between cloud-isolated Generative AI models and raw host-level environments. By establishing an MCP-compliant execution layer, it allows an LLM (like Claude) to safely run, parse, and reason over native forensic binaries locally on the target machine. 

### 🔒 The Privacy & Security Edge
Unlike standard AI integrations, **sensitive evidence files (like raw 32GB RAM dumps or internal enterprise network traffic captures) are never uploaded to an external third-party cloud database.** The data remains strictly localized on the endpoint host; only high-level structural metadata and tool outputs are handled by the model, ensuring enterprise-grade data privacy and absolute confidentiality.

---

## 🏗️ Architecture Overview

The system processes data locally through a highly decoupled, non-blocking pipeline:

```text
[ Claude Desktop Client ] 
          │
          ▼  (Local MCP Protocol / JSON-RPC)
[ FastMCP Server (sift_mcp_server.py) ]
          │
          ▼  (Isolated Subprocess Layer / stdin=DEVNULL)
[ Native Host Binaries ] ───►  tshark.exe  (Network Analysis)
                         ───►  vol.exe     (Memory Forensics)
                         ───►  fls.exe     (Filesystem Auditing)