---
title: Secure Remote Desktop Sharing
description: "Professional Personal Project at INSAT: a VNC-based remote desktop system hardened with TLS encryption, certificate-based authentication and role-based access control."
date: 2025-06-11
stack: [VNC / RFB, TLS, PKI, RBAC, noVNC, Next.js, WebRTC, Socket.IO]
repo: https://github.com/Rayene9052/VNCConnect-Project
rank: B
---

> **Professional Personal Project (PPP) · INSAT.** Built with Fatma Trabelsi, Mohamed Amine Achour and Roumaissa
> Fezai, supervised by Dr. Wided Miled Souid.

A secure, working remote desktop solution on the **VNC protocol**, reinforced with **TLS encryption** for
confidentiality and **role-based access control** for user privileges (admin, technician, guest...).

## Security design

- **TLS encryption** and **certificate-based authentication**, backed by a small PKI
- **RBAC** with role-specific feature restrictions
- Hardened configuration of VNC servers and clients
- Tests for latency, performance and access isolation

The project included an in-depth study of the **RFB protocol**, the **TLS handshake** and **PKI**. It was fully
implemented and tested in a virtualized lab with realistic scenarios: secure remote support, supervised teleworking
and limited guest access.

## Web client

The [VNCConnect repository](https://github.com/Rayene9052/VNCConnect-Project) holds a browser-based client
(Next.js, noVNC, WebRTC with Socket.IO signaling) with chat, file sharing, clipboard sync, permission management and
session recording.
