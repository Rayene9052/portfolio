---
title: "Lost Lover: a seven-part OSINT hunt"
description: "Tracking a stolen ruby necklace across a letter, social media, the Wayback Machine, CCTV and car plates, leaked data and what3words."
date: 2025-02-16
ctf: Darkest Hour CTF
category: OSINT
difficulty: Easy-Medium
tags: [osint, wayback-machine, social-media, what3words]
source: https://github.com/Rayene9052/darkest-hour-ctf-writeups/tree/HEAD/Osint
---

<!-- Imported from GitHub by scripts/import_writeups.py. Edit the repo and re-run, or edit here. -->
## Lost Lover 0

### Description
Years ago, a legendary thief named Lucian Moreau and his lover Evelyn Carter pulled off the biggest art heist on Valentine's Day, stealing "The Heart of Aphrodite," a priceless ruby necklace. But something went wrong—Evelyn disappeared, and Lucian was caught. Before his arrest,police thought he hid the ruby and left cryptic messages to find it. Now, someone calling themselves "Aphrodite’s Whisper" is reviving the mystery, dropping love letters and clues online.

You must track down Aphrodite’s Whisper, uncover Evelyn’s fate, and ultimately locate the missing ruby.

flag format: Securinets{xxx_xxxx_xxx} 

### Author : AKKINATOR

In this first challenge of the story, all you had to do is jsut copy and paste the example flag all that description above is just  the context of the story

### FLAG
```
Securinets{xxx_xxxx_xxx}

```

---

## Lost Lover 1

### Description

The case begins with a single, seemingly unimportant clue—a handwritten letter, left behind at the scene of the heist. At first glance, it appears to be a personal note filled with regret and cryptic reflections. But something feels off. The words are emotional, but they don’t reveal much.

However, a true investigator knows that secrets often hide beneath the surface. Could the letter itself contain something more?

https://dh.securinets.tn/files/8f5bf3b58bb4bb775ed135ff0f124cda/Letter.jpg?token=eyJ1c2VyX2lkIjo1LCJ0ZWFtX2lkIjoyLCJmaWxlX2lkIjoyN30.Z7NY5Q.dtwvKiKQDgs2H0ksM6D0zKAG0e4

Flag format: Securinets{Sender}

### Author : AKKINATOR

This challenge comes with an image once you download the image the first thing you do is to check the metadata. 
If you are on Kali Linux, you can just run the following command:
exiftool Letter.jpg
if you don't have Kali you can just go to https://www.aperisolve.com then upload the image and scroll down to to the exiftool section.
Once you have the metadata all you have to do is try to find something  catchy.
By scrolling down you will see that the authour of the image is a strange name and that is the flag we're looking for.
![image](/images/writeups/darkest-hour-lost-lover/capture-d-cran-2025-02-17-164544.png)

### FLAG
```
Securinets{AphroWhisper}

```

---

## Lost Lover 2

### Description

A social media account led you to an old post. A post stands out—a sentimental message about a place where they always met. It seems like someone tried to cover their tracks. However, you know that the internet never forgets.Uncover the name of the street where they used to meet.

Flag format: Securinets{Street_Name}

### Author : AKKINATOR

The first step in this challenge is to find the social media account in question. To do that we'll use  www.idcrawl.com.
You type the name we found on the previous challenge and you will see that there is Twitter account with that username.

![Twitter](/images/writeups/darkest-hour-lost-lover/twitter.png)

in this account you will see a post that has an image of some location. In order to find the place we first need to download the image and then perform reverse image search.

![image](/images/writeups/darkest-hour-lost-lover/image.jpg)

 Now all you have to due is try to find more info about that place.
 I found this website which has almost the same exact image 
 https://www.desmoulin-architectures.com/diapo?page=realisations&groupe=nouveau-morax
 from there we can see that the building name is "HOPITAL LARIBOISIERE" and that's our final clue.
 The final step is to look for the location on Google Maps and copy paste the street name.

 ![image](/images/writeups/darkest-hour-lost-lover/maps.png)

### FLAG
```
Securinets{Rue_Ambroise_Pare}

```

---

## Lost Lover 3

### Description

Your investigation is picking up momentum.The social media account shared once a blog about the incident that happened on 14 fev 2013 but it's no longer there. Your mission is to discover where the incident happened.

Flag format: Securinets{Location_Name}

### Author : AKKINATOR

The description mentions that there was a blog that was no longer there which could mean the blog was deleted. Therefore we get the idea to look for the archives or cached pages of the user's twitter account. A famous online tool would be Wayback Machine
'https://web.archive.org' however this website doesn't show any results. So we continue to look for other archiving tools.
The one i used in this challenge is www.archive.is by copyinng the user profile URL and pasting it in the website we get an archived page of the account containing a new post which is the blog we're looking for 
(https://medium.com/@SilentEcho23/mystery-at-the-train-station-a-lovers-disappearance-leaves-more-68de9418af0a)

![image](/images/writeups/darkest-hour-lost-lover/blog.png)

The title of this blog was all we needed to get to our flag. the title mentioned a train station so we go back to Google Maps and search for a train station near the street we found in previous challenge and there is our flag

![image](/images/writeups/darkest-hour-lost-lover/gare.png)

### FLAG
```
Securinets{Gare_du_Nord}

```

---

## Lost Lover 4

### Description

Somewhere out there u found a Screenshot of the
incident from a cctv camera can u found the full modem of
the car and it's Putting into circulation date.
Flag format: Securinets{Car_model_dd-mm-yyyy}


### Author : AKKINATOR

The description of the challenge might not help much by saying 'somewhere out there'. However all  you have to do here is to look for the secreenshot in the blog we found in the previous challenge. By clicking the user's account >> about you'll find the secreenshot which shows the car plate

![image](/images/writeups/darkest-hour-lost-lover/screenshot.jpg)

The next step is to go to this website (https://immatriculation-auto.info/en) and put the car plate number there and it will show you all the info you need for the flag

![image](/images/writeups/darkest-hour-lost-lover/plate.png)

### FLAG
```
Securinets{Peugeot_207_27-09-2011}

```

---

## Lost Lover 5

### Description

The same person decided to leak some crucial data where
he uncovered the role of evelyn in the case, how, Why she
disappeared and where did she hide the ruby neckless.
Your mission is to find the new name she goes by and her
role in our case.
flag format: Securinets{Her_New_Name_Role_In_Case}

### Author : AKKINATOR

in this task you have to find the person's account (SilentEcho23) that leaked the data.
When searching i came across an instagram account with the same username which has a link in his bio and that is the link that has the data we're looking for.

![image](/images/writeups/darkest-hour-lost-lover/account.png)

the link gives us 2 files which we have to download

![image](/images/writeups/darkest-hour-lost-lover/leak.png)

the first file 'Legal Documents.rar' is a zipped file when trying to extarct it it will ask you for a password.
the second file is a hint to the password which is in one of the poems of the user's twitter account.

So we go back the twitter account and we find the following poem

![image](/images/writeups/darkest-hour-lost-lover/poem.png)

Now by copy pasting the poem in (https://codewithrockstar.com/online.html) you'll get the hidden password which is 'mysterious'
Once you unzip the file you'll have 3 .txt files. The only one you'll need is "Legal Documents.txt"

![image](/images/writeups/darkest-hour-lost-lover/legal.png)

By reading this file you'll find all the details you need for the flag

### FLAG
```
Securinets{Evelyn_Carter_Witness}

```

---

## Lost Lover 6

### Description

In the last act you track the locker just to find this
ecnrypted message left Inside. Try digging for the true
Reason Eve did it all.
flag format: Securinets{Reason}

![image](/images/writeups/darkest-hour-lost-lover/clue-ish.jpg)

### Author : AKKINATOR

By looking at the image provided with this challenge, we get the idea to search in (https://what3words.com/) which is website that assigns a unique combination  of three words to each bloc in Google Maps.
By searching for the words we have we'll find someplace 'Etang de la Jacqueminiere'

![image](/images/writeups/darkest-hour-lost-lover/what.png)

The next step is to search for that place in Google Maps.In the comments section you'll come across a letter uploaded by someone called Lost Lover which has our flag

![image](/images/writeups/darkest-hour-lost-lover/free.png)

By downloading the letter and reading it you'll find the reason we're looking for

### FLAG
```
Securinets{Freedom}

```
