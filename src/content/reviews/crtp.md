---
title: "CRTP review: 25 hours inside Active Directory"
description: "I won the voucher in a CTF, started with only the basics of Active Directory, and passed. How the lab, the exam and the report went, and the mistakes to avoid. No exam spoilers."
date: 2026-12-17
cert: CRTP
issuer: Altered Security
difficulty: Medium
tags: [crtp, active-directory, red-team, certification]
link: https://www.alteredsecurity.com/adlab
---

Hello everyone! In this post I want to share my experience with the **CRTP** (Certified Red Team Professional) from
Altered Security, which I passed on 7 October 2026.

It all started with a CTF. My team won the Securicon CTF Finals, and the prize was a CRTP voucher: 30 days of lab, the
exam, and access to the videos and course material for good. At that point I only knew the basics of Active Directory,
so I had some learning to do.

Here's how it went, from the first day of the course to the report. And don't worry, there are no spoilers about the
exam.

![Certified Red Team Professional certificate awarded to Rayene Knani by Altered Security, 7 October 2026](/images/reviews/crtp-certificate.jpg)

## Learning it

I simply followed the course, and honestly that was enough. It's very clear, it's full of examples, and it takes you
from enumerating a domain all the way to Kerberos attacks, delegation, AD CS and trusts between forests. You watch or
read how an attack works, then you go and do it yourself in the lab. It also shows you how to protect against these
attacks, not only how to pull them off.

If I had to pick the hardest part, I'd probably say forest trusts.

One thing that reassured me afterwards: every attack I needed in the exam was in the course. The exam only uses some of
them, so you actually leave the course knowing more than the exam asks for.

## The exam

You get 25 hours, and the goal is to compromise the machines step by step. The techniques are the ones you practised in
the lab, so nothing should look completely foreign. It's still a little harder than the lab, and the reason is simple:
there's no walkthrough anymore.

In the lab, you know which attack you're practising. In the exam, nobody tells you what to use now or what it will lead
to next. And it's usually not one tool that solves one problem, it's a chain of ideas. You find something, you ask
yourself what it gives you, you enumerate again, and you try to connect it to the rest.

![Loop: enumerate, find something, ask what it gives you, use it to get new access, then enumerate again](/images/reviews/crtp-chain.svg)

I got stuck a lot. There were some stressful moments, with the clock running and me not finding a new path or a way to
the next machine. That's part of it. I took some rest in the middle, came back, and finished after around 11 hours.

## The report

After the exam you have another 48 hours to send your report. I slept a little, then wrote mine in about 4 hours. From
the start of the exam to the finished report, it took me less than 21 hours, sleep included.

![Timeline: 11 hours of exam, some sleep, 4 hours of report, all done in under 21 hours, before the 25-hour limit](/images/reviews/crtp-timeline.svg)

What helped was taking screenshots of every single step during the exam. Do that, even for things that look
unimportant, because you never know which one you'll need later.

One important thing: AI-generated reports are not allowed, so write it yourself. I wrote all of mine by hand: what I was
thinking, what I did, and a screenshot with a short description. It doesn't need to be long. It just needs to be clear, with each step leading naturally to the next one. I'd
also add a cover page, a table of contents and a small summary of the tools you used.

## What I'd tell you before you start

Please don't neglect the 30 days of lab. The biggest mistake would be to go straight to the exam, so take your time,
finish the whole lab, and save yourself the surprises.

Prepare your tools too. In the practice lab they're already there waiting for you, but in the exam they're not. You get
them in a zip file with the lab, so keep it ready.

And don't let the stress win. Eat normally, take regular breaks, stay cool. If you've been stuck on something for a long
time, it's probably a sign to step back, rethink your approach and enumerate more.

## So, is it worth it?

It was really worth the time. You practise on Active Directory targets with real-world examples and attack paths, and
you come out understanding both how to attack them and how to protect them. And at the end you're certified, with a
certification that's recognized in the red team world and that you earned in a fully hands-on exam.

I wouldn't call it beginner friendly though. I'd say it's medium: get the basics first, read the course or watch the
videos, do the whole lab, and then go for it.

Good luck!
