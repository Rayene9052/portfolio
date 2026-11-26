---
title: Distributed Network Anomaly Detection
description: "A multi-agent system that monitors a simulated network, detects CPU and bandwidth anomalies on each node, and correlates them centrally to spot distributed or coordinated attacks."
date: 2025-12-20
stack: [Python, Mininet, JADE, Multi-agent systems, MySQL, Grafana, Matplotlib]
rank: B
---

> Team project with Farah Ayeb, Meriem Melki and Fatma Trabelsi.

A distributed system for **network monitoring and anomaly detection**, built around a **multi-agent architecture**.

## What it detects

- **CPU overload** on a node
- **Bandwidth saturation**
- **Distributed anomalies** hitting several nodes at once, which may point to coordinated or malicious activity

## Architecture

| Component | Role |
| :-- | :-- |
| **Mininet** | Simulated network environment for development and testing |
| **Local agents** (Python) | Collect system metrics in real time and detect anomalies on their own node |
| **Central server agent** (JADE) | Correlates alerts across the network to tell isolated incidents from distributed events |
| **MySQL** | Stores detected anomalies |
| **Grafana & Matplotlib** | Visualize correlation alerts and per-node CPU usage |

The key idea is correlation: one node spiking is an incident, but several nodes spiking together is a pattern worth
investigating as a possible attack.
