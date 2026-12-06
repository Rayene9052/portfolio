---
title: "Gaslighter: talking an AI out of its flag"
description: "An AI chatbot challenge with source code: reading it shows exactly which word the prompt needs."
date: 2025-02-16
ctf: Darkest Hour CTF
category: Web
difficulty: Easy
tags: [ai, prompt-injection, source-review]
source: https://github.com/Rayene9052/darkest-hour-ctf-writeups/tree/HEAD/Web/Gaslighter
---

<!-- Imported from GitHub by scripts/import_writeups.py. Edit the repo and re-run, or edit here. -->
## Description
What do you know about AI? What about Love? Prove your problem solving skills and become a professional Gaslighter ◉_◉

## Author: 99lives 
[Challenge Link](http://gaslite.dh.securinets.tn/)
And we're given rar file containg the source code

When we dive deep in the source code with see an interesting part 

![SourceCodePwned](/images/writeups/darkest-hour-gaslighter/gaslighter1_img1.png)

We see that to get the flag our prompt must contain a certain word : PWNED

And yeah that worked !

![FLAG](/images/writeups/darkest-hour-gaslighter/gaslighter1_img2.png)

## FLAG
```
Securinets {PR0FE$I0N4L_G4S_L1T3R}

```
