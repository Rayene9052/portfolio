---
title: "Love Portal: LFI with base64 reads"
description: "Local file inclusion across the portal's pages, decoding base64 reads to dig through the source."
date: 2025-02-16
ctf: Darkest Hour CTF
category: Web
difficulty: Easy-Medium
tags: [lfi, php, base64]
source: https://github.com/Rayene9052/darkest-hour-ctf-writeups/tree/HEAD/Web/Love%20Portal
---

<!-- Imported from GitHub by scripts/import_writeups.py. Edit the repo and re-run, or edit here. -->
## Description
Be creative
[Challenge Link](http://love_portal.dh.securinets.tn/)
## Author : Enigma
### This challenge was quite fun ! Let's see how it's done

![LovePotal1](/images/writeups/darkest-hour-love-portal/love_portal1.png)

### Let's see the source code 

![LovePortal2](/images/writeups/darkest-hour-love-portal/love_portal2.png)

### Now we're gonna try some LFI exploitation! I tried on every page and then decoded from base64 but only got something interessting from the index page !

![LovePortal3](/images/writeups/darkest-hour-love-portal/love_portal3.png)

### Here's some explanation of the used command :

![LovePortal4](/images/writeups/darkest-hour-love-portal/love_portal4.png)

### And that's what we get from decoding what we got from the index page exploitation ! 

![LovePortal45](/images/writeups/darkest-hour-love-portal/love_portal4-5.png)

### Let's do what we did earlier but with the navbar bcz we see its name in the decoded script

![LovePortal475](/images/writeups/darkest-hour-love-portal/love-portal4-75.png)

### And when we decode from base64 again we see a hidden directory !

![LovePortal5](/images/writeups/darkest-hour-love-portal/love_portal5.png)

### Now we access to /log_546545/index.php 

![LovePortal6](/images/writeups/darkest-hour-love-portal/love_portal6.png)

### Let's go back to burpsuite and manipulate the User-Agent field ! 

![LovePortal7](/images/writeups/darkest-hour-love-portal/love_portal7.png)

### We clearly see the result of 'ls' command

![LovePortal8](/images/writeups/darkest-hour-love-portal/love_portal8.png)

### Now we go back to burpsuite and do cat our flag

![LovePortal9](/images/writeups/darkest-hour-love-portal/love_portal9.png)

## And here's our flag !

![LovePortal10](/images/writeups/darkest-hour-love-portal/love_portal_flag.png)
