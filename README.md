# Frost Risk Checker (Team Ctrl Freaks)

Built for **Winter Hacks 2026** (WeMakeDevs x AWS Builder Center).

## Problem
Overnight winter frost can damage crops and sensitive plants with little warning. Small growers and gardeners need an automated, low-effort way to monitor temperature and dew point and get alerted before conditions cross into frost risk.

## Architecture & AWS Integration
This project uses three AWS services via the official Python boto3 SDK (run locally with moto for zero-cost testing and demonstration):
1. **Amazon EventBridge** - Scheduled rule (frost-risk-schedule, rate(1 hour)) that triggers the checker.
2. **AWS Lambda (frost-risk-checker)** - Evaluates temperature and dew point spread to classify frost risk as NONE, LOW, MODERATE, or HIGH.
3. **Amazon SNS (frost-alerts-topic)** - Publishes an alert notification whenever risk reaches MODERATE or HIGH.

## How to Run Locally
- Create venv: python -m venv .venv
- Activate venv: .\.venv\Scripts\Activate.ps1
- Install deps: pip install -r requirements.txt
- Run: python run_local.py

## Team - Ctrl Freaks
- Bilakanti Chandradeep
- Sravya Kandukuri
- Laharika Bandi
- B S Jovith Sai

## AI Coding Tools Used
- Gemini in Chrome (architecture guidance, scaffolding boto3/moto runner, and documentation formatting).
