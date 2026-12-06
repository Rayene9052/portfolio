---
title: "GDBjail 1: escaping a debugger jail"
description: "A GDB session behind a blacklist that only blocks the python commands."
date: 2025-02-16
ctf: Darkest Hour CTF
category: Misc
difficulty: Easy
tags: [jail, gdb]
source: https://github.com/Rayene9052/darkest-hour-ctf-writeups/tree/HEAD/Misc/GDBjail1
---

<!-- Imported from GitHub by scripts/import_writeups.py. Edit the repo and re-run, or edit here. -->
## Description
Lets see how you escape hell , i mean gdb
## remote  connection
nc pwn.dh.securinets.tn 2016

And we're given a python code

```
import gdb 

# gdb -x jail.py main
gdb.execute("start")

while 1:
    
    try :
    
        command=input("> ")
        parts=command.split()  
    
        blacklist=["python","python-interactive"]
        ## validation 
        for blacklisted_word in blacklist:
            if parts[0] in blacklisted_word : 
                print("!!!! no pasaran !!!!")
                continue

        gdb.execute(command)
    except gdb.error as e:
        print(e)
    except : 
        pass        

```

AI helped me on this one , i asked it how to get a shell from a GDB environment and under those restrictions to get a flag and he gave me some commands from which this one worked !  


![GDB1](/images/writeups/darkest-hour-gdbjail-1/gdb1.png)
