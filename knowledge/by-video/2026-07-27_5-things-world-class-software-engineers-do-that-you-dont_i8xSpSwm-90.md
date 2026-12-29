# 5 Things World Class Software Engineers Do That You Don’t

[Watch the video](https://www.youtube.com/watch?v=i8xSpSwm-90) · 12 takeaways

## "What was I able to do this month that I couldn't do last month?"

*1:05 · Kun Chen · question · Learning*

This monthly question detects stagnation early. Waiting for a missed promotion is a very late indicator: you've already lost at least a year.

> what did I do this month that I couldn't do

## At the start of each month, write "by the end of the month, I'll be able to…"

*2:11 · Steve Huynh · method · Learning*

One new capability per month, avoiding both one skill per year and scattered learning with every new tool. Phrase it as an action (deploy an application, diagnose a production incident, design a system), not as a topic ("learn Kubernetes"). After a year, twelve tangible advances.

> At the start of each month, write one sentence. "By the end of this month, I'll be able to"

## Individual output has a ceiling: go through others

*3:17 · Michael Novati · anecdote · Promotion and levels*

Having gone from intern to principal at Meta in 6 years by being the "coding machine", he hit a wall; the feedback was to widen his influence, not to code more. He organized a code health summit bringing together a dozen people in charge of difficult migrations, which earned him the step up.

> There's only so much one person can do themselves. The coding machine is a lone wolf kind of thing.

## Be an amplifier, not an oracle

*3:49 · Steve Huynh · advice · Leadership*

The senior who knows everything and approves every design thinks they are valuable but is the biggest bottleneck. Making others progress benefits them, the company and you, who are credited with an impact beyond your own two hands.

> World-class engineers are amplifiers, not oracles. You want to be an improver, not an approver, because software is a team sport.

## Absorbing complexity for the customer: get object, put object

*5:31 · Steve Huynh · example · Engineering craft*

According to Christopher Brown (distinguished engineer at Nvidia, founding engineer of EC2), in the early days of S3 the engineers wanted to expose their sophisticated structure and Bezos demanded get object, put object, redundant and fast. At Prime Video, Steve dug through logs and telemetry to make the play button work: the customer doesn't care how elegant the architecture is.

> the customer doesn't care how intellectually stimulating your architecture is. They care about whether your video plays.

## Before choosing a piece of work: "if I solve it perfectly, what gets better for the customer?"

*6:04 · Steve Huynh · method · Productivity*

Ask the question to choose what to work on and favor the pieces of work where the answer is clear. Michael Novati adds that a very good solution to the wrong problem is worse than doing nothing.

> If I solve this perfectly, what gets better for the customer or user?

## The imaginary problem: a scale you'll never have

*6:36 · Steve Huynh · example · Engineering craft*

A team wanted to spend months on infinitely extensible schemas and multi-region failover for thousands of requests per second when it didn't have one. A new region had to be launched with a few functions. Instead of talking about hacking something together, he had them specify which dimension actually needed to scale.

> a version of the wrong problem I saw constantly at Amazon is the imaginary problem.

## Size for the next order of magnitude, not for infinity

*7:09 · Steve Huynh · method · Engineering craft*

At 1,000 users, ask what breaks at 10,000 and design for that: a system built for a future that never arrives costs time and money. With every design, ask what the next realistic level is and what exactly breaks.

> World-class engineers scale for the next order of magnitude, not for infinity.

## His skipped load test: 8 hours of outage, then a tool used everywhere

*7:43 · Carlos Arguelles · anecdote · Engineering craft*

As a young tester at Amazon, he skipped the load test of a component before Black Friday; he brought down the database. His director asked how to keep it from happening again; he built TPS Generator, a generic load testing tool used by almost every pipeline at Amazon and AWS. Today he is a senior principal.

> How are you going to prevent this from ever happening again?

## In an interview, failure matters less than what you did after

*8:48 · Carlos Arguelles · criterion · Behavioral interview*

His story: we skipped the tests and caused an outage, we built the infrastructure and trained the company. The average engineer fixes quickly and hopes people forget; the excellent one asks what they can change so that nobody makes the mistake again.

> I don't care that you failed. I care what you did after the failure.

## Approving a PR means putting your name on it

*10:27 · Steve Huynh · opinion · Engineering craft*

Code review spreads responsibility; a rubber stamp signs off on unread code. Only a human can judge whether the change fits the system and solves the customer's real problem. Agents speed up writing, but review doesn't keep up.

> So a rubber stamp just puts your name on code that you didn't read.

## The deepest skill: reinventing yourself

*11:34 · Steve Huynh · anecdote · Learning*

In nearly 20 years, the job he had been hired for disappeared at least six times (tools, products, languages). Those who succeeded were the ones who quickly became useful in an unfamiliar domain. Carlos Arguelles rebuilt himself three times and AI is shortening the lifespan of knowledge.

> the deepest skill isn't any specific tool or language. It's meta learning.

