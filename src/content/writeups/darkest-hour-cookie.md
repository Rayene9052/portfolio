---
title: "Cookie: the crypto is in the session"
description: "A plain register and login page, where the real challenge is the session cookie."
date: 2025-02-16
ctf: Darkest Hour CTF
category: Crypto
difficulty: Medium
tags: [cookies, encoding, cyberchef]
source: https://github.com/Rayene9052/darkest-hour-ctf-writeups/tree/HEAD/Crypto/Cookie
---

<!-- Imported from GitHub by scripts/import_writeups.py. Edit the repo and re-run, or edit here. -->
## Description

This is a cryptography task I swear ...

[Challenge Link](http://cookie.dh.securinets.tn/register)

**Author:** Nedim  
So we're just given a register and a login page , after making an account and trying to login to it we have a look at the cookie there 
![Access Denied](/images/writeups/darkest-hour-cookie/access_denied.png)

Let's try to decode it with cyberchef 

![CyberChef](/images/writeups/darkest-hour-cookie/cookie1.png)

Well there is nothing to see here , but the thing is  we must notice that the cookie changes everytime when you change the username . It's like  the cookie  depends  somehow on  the username . After some thinking i noticed that the operation occuring is a XOR operation between the username and the cookie . 
## Time to get the key ! 
![CyberChef2](/images/writeups/darkest-hour-cookie/cookie2.png)
The XOR operation is occuring in the middle of the cookie , so the key here is EAXYXOR ! We're almost there , now let's decode the cookie with that key .
![CyberChef3](/images/writeups/darkest-hour-cookie/cookie3.png)
We got something really interesting !! a boolean logic variable named isadmin set to 0 and the username ! So let's try changing isadmin to 1 and the username name to admin , XOR it again with the same key , and put it back in the website !
![CyberChef4](/images/writeups/darkest-hour-cookie/cookie4.png)

AND HERE IS OUR FLAG !! This challenge got few solves ( 2 or 3 ) meanwhile it wasn't that hard as an idea 

![FLAG](/images/writeups/darkest-hour-cookie/flagcookie.png)
