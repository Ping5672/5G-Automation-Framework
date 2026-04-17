# 5G Core Network Automation Framework (PoC)

A lightweight, scalable, and modular automation framework designed for 5G Core Network testing. This project simulates the interaction between a **gNodeB (gNB)** and the **Access and Mobility Management Function (AMF)** within a 5G Core environment.

## 🚀 Overview

This framework implements an automated **End-to-End (E2E)** test suite for 5G Control Plane signaling. It leverages containerization to ensure environment consistency and Python's robust networking libraries for signaling simulation.



## 🛠️ Tech Stack

* **Language:** Python 3.11+
* **Testing Framework:** Pytest (with HTML reporting)
* **Networking:** Socket (L4 TCP/UDP), Scapy (Packet Crafting & Inspection)
* **Infrastructure:** Docker & Docker-Compose
* **Traffic Analysis:** Npcap (for Windows environments)
* **Observability:** Standard Python Logging (Rotating file handlers)

## 🏗️ Architecture

The system follows a three-tier architecture:
1.  **System Under Test (SUT):** A containerized 5G Core (AMF Simulator backed by MongoDB) deployed via Docker.
2.  **Test Driver (gNB Simulator):** A Python-based engine that handles TCP/SCTP socket connections and executes signaling procedures.
3.  **Validation Layer:** Integrates Scapy for deep packet inspection and Pytest for behavioral assertions.

## 🌟 Key Features

* **Automated Registration Procedure:** Simulates UE/gNB Registration requests to the AMF.
* **Deep Packet Inspection (DPI):** Uses Scapy to validate L3 (IP) and L4 (TCP) headers and flags.
* **Modular Fixtures:** Utilizes Pytest fixtures for seamless setup and teardown of socket sessions.
* **Robust Logging:** Detailed execution logs with timestamps and severity levels for post-mortem analysis.
* **Comprehensive Reporting:** Generates self-contained HTML reports for stakeholders.

## 📖 Getting Started

### Prerequisites
* Docker & Docker-Compose
* Python 3.11+
* Npcap (If running on Windows)

### Installation
```bash
# Clone the repository
git clone [https://github.com/yourusername/5G-Automation-Framework.git](https://github.com/yourusername/5G-Automation-Framework.git)
cd 5G-Automation-Framework

# Install dependencies
pip install -r requirements.txt


Execution

Launch the SUT:
Bash

docker-compose up -d


Run Automation Tests:
Bash

python -m pytest --html=report.html --self-contained-html
📊 Test Scenarios
Positive Test: Validates successful UE registration (HTTP 200 OK).

Negative Test: Handles connection refusal for invalid ports/services.

Packet Integrity: Verifies TCP SYN flags using Scapy during the handshake phase.

📬 Contact
Ping Hsieh - binglin55621@gmail.com