---
title: "Catstruction: the flag is at /flag"
description: "The usual recon comes up empty, so the solve starts from the page source."
date: 2025-02-16
ctf: Darkest Hour CTF
category: Web
difficulty: Easy
tags: [web, source-review]
source: https://github.com/Rayene9052/darkest-hour-ctf-writeups/tree/HEAD/Web/Catsruction
---

<!-- Imported from GitHub by scripts/import_writeups.py. Edit the repo and re-run, or edit here. -->
## Description
the flag is at /flag

## Author : Chuuya

[Link](http://catstruction.dh.securinets.tn/)

When we start the challenge we see this website
![Cats1](/images/writeups/darkest-hour-catstruction/catrsut1.png)
The first idea is to check robots.txt , gobuster and other methods but all led to nothing , let's just focus on the source code 
![Cats2](/images/writeups/darkest-hour-catstruction/catrsut2.png)
We see we don't have hints or smth here but we have the image we see in the initial website .Let's click on it.
![Cats3](/images/writeups/darkest-hour-catstruction/catrsut3.png)
When we see the word file , a commun idea here is to check LFI(local file inclusion) vuln !
And after adding paths again and again i got  an  image 
![Cats4](/images/writeups/darkest-hour-catstruction/catrsut4.png)
Editing it with NotePad gave us our flag !
![Cats5](/images/writeups/darkest-hour-catstruction/catrsut5.png)
