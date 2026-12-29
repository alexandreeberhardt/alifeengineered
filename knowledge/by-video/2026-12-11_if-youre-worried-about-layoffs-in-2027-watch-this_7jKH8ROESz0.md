# If You're Worried About Layoffs in 2027, Watch This

[Watch the video](https://www.youtube.com/watch?v=7jKH8ROESz0) · 16 takeaways

## Volatility is the new normal: there will be cuts and hires

*0:00 · Steve Huynh · opinion · Career choices*

Companies eliminated tens of thousands of jobs betting on AI, then less than a year later are hiring for those same roles. The point is to be on the right side of the change.

> there are going to be more cuts, but there are also going to be more hires.

## AI has multiplied the writing of code, not its verification or its operation

*1:40 · Steve Huynh · opinion · Engineering craft*

At Meta code changes increased by 220% in one year and major incidents by 40%. When a change was shipped every one or two weeks, everything could be verified; now each change has to be confirmed as doing what was intended without breaking something else.

> AI scaled the code writing. Checking it and running it are not scaling with AI right now.

## AI can be responsible for the work but cannot be accountable for it

*2:13 · Steve Huynh · opinion · AI*

Amazon had a public incident where AI deleted a database or something like that, after which a senior had to review every piece of code. AI does not suffer the consequences; the human remains accountable for what is critical.

> AI can be responsible for the work, but it can't be accountable for the work.

## What does not change: the quality of the result for the customer

*2:47 · Steve Huynh · criterion · Company culture*

Bezos's framework, taken up by a memo from Amazon principal engineers: also look at what will not change. The customer does not care whether AI was used; you own the results.

> You own the outputs.

## Check everything that goes out under your name and build a reputation for quality

*3:22 · Steve Huynh · advice · Visibility*

Before delivering, whether written by AI or not, check that the intent really is in the change. A reputation for producing a lot of code disappears; one for building solid things without breaking production is useful. "The agent did it" doesn't fly, and he doesn't give a precise process because it would be outdated in 3 months.

> a reputation for building quality stuff and not breaking

## Changing five things at once: the outage disappears and nobody knows why

*5:37 · Steve Huynh · anecdote · Engineering craft*

On call at Amazon, the juniors would try five things at once, and the person paged next would start over. Same flaw today when you paste errors into an AI and accept a batch of changes.

> Keep doing that over and over and the error clears, but no one knows what cleared it or if something else broke the process.

## Reliability and operations are in high demand

*5:37 · Steve Huynh · opinion · Career choices*

Those who keep the systems up aren't laid off. Testing, operations and reliability are merging, and "AI SRE" is a very sought-after job; dynamic systems are an area where AI has made little progress for now.

> Nobody is firing the people who are keeping the systems up.

## Diagnose by binary search and only one change at a time

*6:42 · Steve Huynh · method · Technical interview*

The best people on incident calls do a binary search, cutting the search space in two at each iteration. Two simultaneous fixes prevent you from knowing which one worked, or even whether it resolved itself.

> they made one change at a time because if you do two fixes at once and it works, now you don't know which one fixed it

## Against layoffs, move toward the work others avoid

*7:15 · Steve Huynh · method · Career choices*

Start with on-call: be on the call, limit the damage (rollback, failover), try the fixes one by one while documenting each result, then volunteer for the postmortem and get to the root cause.

> Do the unsexy work that no one else will.

## Take ownership of a system that nobody on your team wants

*7:49 · Steve Huynh · advice · Visibility*

On-call is just one example: taking charge of an orphaned system, often the data, makes you indispensable. Boring, old tasks are often the critical tasks.

> Just pick a system on your team nobody wants to own and take it

## Learn the house style: your change should blend in with the others

*10:00 · Steve Huynh · advice · Engineering craft*

Just as a law firm has its way of writing, a team has its steps, its way of testing and deploying. Code that passes the tests but skips these steps is sent back, and the team blames the misunderstanding on you. AI adapts poorly to these habits.

> you want your change to be indistinguishable from all of the other changes that are there.

## Before you prompt, look at how the team already did it, and why

*11:06 · Steve Huynh · method · Learning*

When joining a team: read how it's done, understand what an existing test says, then write your own their way with AI. Without freezing the process: you're its steward, and knowing the why is what AI doesn't do.

> Before you prompt, look at how the team already did it.

## Layoffs pushed out critical people who were then called back

*11:06 · Steve Huynh · opinion · Company culture*

Companies only found out after they were gone. He advises being the expert who knows how everything holds together, like the tiny block that supports the tower of digital infrastructure in the XKCD comic.

> people who turned out to be critical and didn't find out until they were gone.

## Choosing projects is the most critical part of the job

*12:11 · Steve Huynh · advice · Engineering craft*

One excellent big project beats 25 projects of which 10 are false starts, 10 have no real problem and 5 are of no interest. AI makes starting cheap, but solving the wrong problem is worse than doing nothing.

> A solution to the wrong problem is worse than doing nothing at all.

## The higher you go, the more the work comes down to a few high-stakes judgments

*12:11 · Steve Huynh · criterion · Promotion and levels*

At Amazon, deciding to launch Prime or third-party sellers could take months. The value of the high levels is in these decisions, which even frontier AI companies keep human.

> The higher and higher level you get at work, the more your work consists of just a few high stakes and consequential judgments.

## Ask "should we build it?" then match the effort to the blast radius

*13:20 · Steve Huynh · method · Engineering craft*

Ask yourself whether you should build, continue or pivot, then what happens if it goes wrong. A script that pulls your own contributions can be hacked together; changing a public API (a one-way door) requires bringing the stakeholders together and having a human make the call.

> be intentional about the blast radius of the change. If this goes wrong, how bad is it?

