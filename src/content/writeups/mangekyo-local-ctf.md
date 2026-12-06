---
title: "Mangekyo Local CTF: the web challenges I authored"
description: "Eleven web challenges for SecuriNets ISTIC's Naruto-themed CTF, from a view-source warmup to SSRF with a decimal loopback address."
date: 2026-02-11
ctf: Mangekyo Local CTF
category: Web
tags: [challenge-author, sqli, ssti, ssrf, jwt, idor]
recap: true
---

**Mangekyo Local CTF** was an on-site, Naruto-themed CTF organized by **SecuriNets ISTIC** at ISTIC Borj Cedria. I
wrote the web category, and fittingly, it now sits on a Naruto-themed blog.

## The lineup

Sorted from the warmup to the hardest:

| Challenge | Difficulty | Bug |
| :-- | :-- | :-- |
| [marhbe_bik](/writeups/mangekyo-marhbe-bik/) | Easy (welcome) | Key hidden in client-side JavaScript |
| [sqli1](/writeups/mangekyo-sqli1/) | Easy | SQL injection login bypass, as the right user |
| [DocuShare](/writeups/mangekyo-docushare/) | Easy | `robots.txt` user leak + IDOR |
| [sqli2](/writeups/mangekyo-sqli2/) | Easy–Medium | UNION-based SQLi through `sqlite_master` |
| [PHP](/writeups/mangekyo-php/) | Easy–Medium | `strcmp()` type juggling with an array |
| [Based Corps](/writeups/mangekyo-based-corps/) | Medium · 325 pts | Command injection, hex-encoded |
| [Intra](/writeups/mangekyo-intra/) | Medium · 350 pts | SSRF with a decimal loopback IP |
| [Biscuits](/writeups/mangekyo-biscuits/) | Medium · 400 pts | XOR-encrypted session cookie forgery |
| [Blue Waves](/writeups/mangekyo-blue-waves/) | Medium | Jinja2 SSTI in a search preview |
| [JWT](/writeups/mangekyo-jwt/) | Medium | Weak HS256 secret cracked with John |
| Tabi3a Jemila | Medium–Hard · 500 pts | Nobody really attempted it, so the writeup stayed secret. It's [here now](/writeups/pioneers25-tabi3a/) |

Most writeups solve the challenge black-box first, then look behind the scenes at the source to show exactly why
the bug exists and how to fix it.
