---
title: Intelligent Endpoint Detection & Response
description: "INSAT end-of-year project: a Windows EDR on Sysmon and the ELK stack, with Sigma detections mapped to MITRE ATT&CK, machine-learning risk scoring, VirusTotal enrichment and automated response."
date: 2026-06-15
stack: [Python, Sysmon, Winlogbeat, Elasticsearch, Kibana, Sigma, MITRE ATT&CK, Machine learning, VirusTotal]
featured: true
rank: A
---

> **End-of-year project · INSAT.** Built with Fatma Doghri, Meriem Melki and Fatma Trabelsi, supervised by
> Mr. Bassem Ben-Salah.

An intelligent **Endpoint Detection & Response** solution aimed at the problems modern SOCs face every day:
detecting sophisticated threats, prioritizing alerts, cutting false positives and responding fast.

## Pipeline

1. **Telemetry**: **Sysmon** records process creation, network connections, file and registry activity on Windows.
2. **Shipping**: **Winlogbeat** forwards the events to **Elasticsearch**.
3. **Detection**: a Python engine analyzes the events with three complementary layers.
4. **Response**: automated response actions on high-risk detections.
5. **Visualization**: **Kibana** dashboards for alerts, timelines and investigation.

## Hybrid detection engine

| Layer | What it brings |
| :-- | :-- |
| **Sigma rules** | Known techniques as portable detection rules, mapped to **MITRE ATT&CK** |
| **Machine learning** | Risk scoring that prioritizes alerts and reduces false positives |
| **VirusTotal** | Threat-intelligence enrichment for hashes, domains and IPs |

Combining signatures, behavior and reputation means each layer covers the blind spots of the others.

## What I took from it

Hands-on experience with endpoint monitoring, threat detection, behavioral analysis and security automation, and a
real feel for the gap between academic detection concepts and day-to-day security operations.
