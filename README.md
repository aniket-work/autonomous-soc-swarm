# Autonomous SOC Analyst Swarm

**How I Automated Security Operations with a Mixture-of-Agents Architecture**

![Title](https://raw.githubusercontent.com/username/repo/main/images/title-animation.gif)

> **How I Automated Security Operations with a Mixture-of-Agents Architecture**

## Overview
This project demonstrates an **Autonomous Security Operations Center (SOC)** powered by a "Mixture-of-Agents" architecture. It synthesizes alerts from Network, Identity, and Threat Intelligence agents to make automated decisions on security incidents.

## Features
- **Multi-Agent Collaboration**: distinct agents for Network, Identity, and Threat Intel.
- **Automated Triage**: Coordinator agent aggregates votes to reduce false positives.
- **Simulation Engine**: Generates realistic attack scenarios (Brute Force, Data Exfiltration).
- **Rich Terminal UI**: Live monitoring of the swarm's thought process.

## Architecture
![Architecture](https://raw.githubusercontent.com/username/repo/main/images/architecture_diagram.png)

## Installation

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

## Disclaimer
The views and opinions expressed here are solely my own and do not represent the views, positions, or opinions of my employer or any organization I am affiliated with. The content is based on my personal experience and experimentation and may be incomplete or incorrect. Any errors or misinterpretations are unintentional, and I apologize in advance if any statements are misunderstood or misrepresented.
