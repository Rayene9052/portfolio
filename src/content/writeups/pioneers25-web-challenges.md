---
title: "Pioneers25 CTF: the 7 web challenges I authored"
description: "From blind NoSQL regex injection to a 5-stage SQLi → auth bypass → command injection chain. The author's side of the CTF."
date: 2026-03-24
ctf: Pioneers25 CTF
category: Web
tags: [challenge-author, nosqli, ssti, graphql, css-injection, hpp]
source: https://github.com/Rayene9052/Pioneers25CTF-Web-Writeups
recap: true
---

For **Pioneers25 CTF**, organized by my team **PixelPioneers25**, I wrote the web category. Every challenge ships
with its source, a `Dockerfile`, a `docker-compose.yml` and a solver, so anyone can replay it locally.

## The lineup

| Challenge | Primary vulnerability | Stack |
| :-- | :-- | :-- |
| [True Warrior](/writeups/pioneers25-true-warrior/) | NoSQL injection (blind regex) | Node.js, MongoDB, Express |
| [CipherNote](/writeups/pioneers25-ciphernote/) | Server-side template injection | Python, Flask, Jinja2 |
| [NexaCorp](/writeups/pioneers25-nexacorp/) | GraphQL introspection + mass assignment + SQL injection | Node.js, GraphQL, SQLite |
| [Tabi3a Jemila](/writeups/pioneers25-tabi3a/) | HTTP parameter pollution | Node.js, Express |
| [SecureMessenger](/writeups/pioneers25-securemessenger/) | SSTI with filter bypass via .NET reflection | ASP.NET Core, RazorLight |
| [Alwen Jemila](/writeups/pioneers25-alwen-jemila/) | CSS injection (non-hex escape bypass) + attribute-selector exfiltration | Node.js, Express, CSS |
| [SnippetVault](/writeups/pioneers25-snippetvault/) | Blind SQLi → auth bypass → admin unlock → command injection | Python, Flask, SQLite |

## How each writeup is structured

1. **Challenge overview**: what the app does and what you're after.
2. **Deployment**: one `docker compose up` to run it locally.
3. **Recon & black-box testing**: for the black-box challenges, how to find the bug without source.
4. **Exploitation**: the step-by-step attack.
5. **Root cause in the source**: the exact lines that make it exploitable.
6. **Key takeaways**: what to learn and how to fix it.

## Why write challenges?

Authoring forces you to understand a bug class from both sides. You have to make the vulnerability reachable,
make sure there's no unintended shortcut, and then explain it. Each writeup is linked in the table above. The source and solvers are on
[GitHub](https://github.com/Rayene9052/Pioneers25CTF-Web-Writeups).
