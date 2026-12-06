---
title: "GDBjail 2: only set, x, continue, help and quit"
description: "The whitelist sequel: escape GDB with just five allowed commands."
date: 2025-02-16
ctf: Darkest Hour CTF
category: Misc
difficulty: Medium
tags: [jail, gdb]
source: https://github.com/Rayene9052/darkest-hour-ctf-writeups/tree/HEAD/Misc/GDBjail2
---

<!-- Imported from GitHub by scripts/import_writeups.py. Edit the repo and re-run, or edit here. -->
## Description 
escape (2)
## Remote
nc pwn.dh.securinets.tn 2017

And we're given a python code
## Code
```
import gdb 

# gdb -x jail.py main
gdb.execute("start")

while 1:
    try :
        command=input("> ")
        parts=command.split()  
        whitelist=["set","x","continue","help","quit"]
        if parts[0] not in whitelist or (not command.isascii()): 
            print("!!!! ya met7ayel !!!!")
            continue

        gdb.execute(command)
    except gdb.error as e:
        print(e)
    except : 
        pass        

``` 

## Method 
Ai also helped me on this one  giving me that command 

![DGBjail2](/images/writeups/darkest-hour-gdbjail-2/gdbjail2.png)

This was not the way  that it's supposed to be done as the author told me , we were intended to write a shell code to manipulate some register values .
This worked because the script only checks if the first argument of the command exists in the whitelist but does not inspect the whole expression. With set $var = system("cat flag.txt"), GDB invokes the system() function, which executes a shell and performs cat flag.txt, printing the flag.
