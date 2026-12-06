---
title: "INFERNO CTF v2: web category recap"
description: "Five web challenges: a WebSocket race in a casino, GraphQL leaks into blind SQLi and SSRF, two file-upload pipelines and a LaTeX injection."
date: 2026-09-04
ctf: INFERNO CTF v2
category: Web
tags: [race-condition, graphql, sqli, ssrf, toctou, jwt]
source: https://github.com/Rayene9052/INFERNO_CTF_V2_Web_Writeups
recap: true
---

INFERNO CTF v2 had a web category where every challenge hid its bug behind a believable feature. Here is the full
set, with links to the complete writeups and solvers.

## The challenges

| Challenge | Difficulty | Bug chain |
| :-- | :-- | :-- |
| [Casino](/writeups/inferno-casino/) | Easy–Medium | IDOR, WebSocket race condition, magic number and JWT |
| [Catalog](/writeups/inferno-catalog/) | Medium–Hard | GraphQL field-suggestion leaks, blind SQLi and SSRF |
| [Quarantined](/writeups/inferno-quarantined/) | Easy | Double extension and an async scanner |
| [Quarantined REVENGE](/writeups/inferno-quarantined-revenge/) | Medium | TOCTOU race in an asynchronous file pipeline |
| [Recipe](/writeups/inferno-recipe/) | Easy | LaTeX injection and a denylist bypass |

## Themes worth remembering

- **Async means race windows.** Casino and both Quarantined challenges reward thinking about *when* a check runs
  compared with *when* the result is used.
- **GraphQL talks too much.** Even with introspection off, field suggestions in error messages can map the schema
  for you.
- **Denylists lose.** Recipe shows that a language with its own escaping layer (TeX's `^^` notation) will always
  rebuild the keyword you tried to block.

Every challenge has its full writeup on this blog. The source, Dockerfiles and solvers are on
[GitHub](https://github.com/Rayene9052/INFERNO_CTF_V2_Web_Writeups), so you can spin each one up locally and follow along.
