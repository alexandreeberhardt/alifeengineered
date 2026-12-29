# Engineering craft

Code quality, architecture, delivery, engineering practices.

Subtopics, with their number of entries and the line where they start:

- Choosing the right problem and starting from the customer (15 entries, line 20)
- Sizing and architecting: simplicity, extensibility, organization (14 entries, line 174)
- Running a project: ambiguity, scope, deadlines, slack (14 entries, line 314)
- Design, reviews and an engineer's responsibilities (9 entries, line 462)
- Fundamentals, code quality and performance (17 entries, line 554)
- Debugging and diagnosing (5 entries, line 728)
- Product quality and zero bugs (5 entries, line 780)
- Tech debt, migrations, rewrites and continuous deployment (8 entries, line 832)
- Reliability, operations and incidents (21 entries, line 912)
- Coding with AI: understanding, verifying, staying accountable (19 entries, line 1132)
- Working with agents and LLMs: architecture, tools, organization (9 entries, line 1326)
- Open source facing AI-generated contributions (4 entries, line 1418)

## Choosing the right problem and starting from the customer

### Choosing projects is the most critical part of the job

*Steve Huynh · advice*

One excellent big project beats 25 projects of which 10 are false starts, 10 have no real problem and 5 are of no interest. AI makes starting cheap, but solving the wrong problem is worse than doing nothing.

> A solution to the wrong problem is worse than doing nothing at all.

Source: [If You're Worried About Layoffs in 2027, Watch This, 12:11](https://www.youtube.com/watch?v=7jKH8ROESz0&t=731s)

### Ask "should we build it?" then match the effort to the blast radius

*Steve Huynh · method*

Ask yourself whether you should build, continue or pivot, then what happens if it goes wrong. A script that pulls your own contributions can be hacked together; changing a public API (a one-way door) requires bringing the stakeholders together and having a human make the call.

> be intentional about the blast radius of the change. If this goes wrong, how bad is it?

Source: [If You're Worried About Layoffs in 2027, Watch This, 13:20](https://www.youtube.com/watch?v=7jKH8ROESz0&t=800s)

### Absorbing complexity for the customer: get object, put object

*Steve Huynh · example*

According to Christopher Brown (distinguished engineer at Nvidia, founding engineer of EC2), in the early days of S3 the engineers wanted to expose their sophisticated structure and Bezos demanded get object, put object, redundant and fast. At Prime Video, Steve dug through logs and telemetry to make the play button work: the customer doesn't care how elegant the architecture is.

> the customer doesn't care how intellectually stimulating your architecture is. They care about whether your video plays.

Source: [5 Things World Class Software Engineers Do That You Don’t, 5:31](https://www.youtube.com/watch?v=i8xSpSwm-90&t=331s)

### A good product manager brings the problem and the context, not the solution

*Steve Huynh · criterion, method*

A good product manager knows the problem, stays flexible on the solution, gives enough context and explains the why, instead of bringing developers solutions that specify how to write the software. Requirements can be expressed in the form "the system does X so that the customer can Y." The product manager defines with the technical team what is being built, and this context helps a lot on complex software. Software has subtle constraints: without understanding the problem, developers come across as uncooperative and cannot propose anything. On the developer side, clarify what the PM wants and do not take their solution at face value.

> a good product manager knows what problems they want to solve for customers but is agnostic or at least flexible

> if you're a Dev make sure you're clear on what the product managers want and don't take their solution at face value

Sources: [How To Deal With Toxic Coworkers, 4:56](https://www.youtube.com/watch?v=gd_q_evF6QI&t=296s); [What Makes A Great Product Manager?, 0:00](https://www.youtube.com/watch?v=sglsqMSHkeA&t=0s)

### Like a DJ: first do the job you were hired for

*Steve Huynh · advice*

What you like doing and what pays don't always coincide; an opening DJ doesn't play only bangers. Do the job asked of you well even when it's not to your taste: engineers often pull projects in selfish directions, which you can only afford when you're the one deciding.

> do a good job for the job they hired you for it may not be your taste but you're a pro now

Source: [Is It Smarter Not To Help Others At Work?, 3:51](https://www.youtube.com/watch?v=lbhnKnzb3I4&t=231s)

### Check that the game is worth the candle before a cost-saving project

*Steve Huynh · method*

Spending 3 months switching databases to save 5,000 dollars a month is a bad calculation: the team's time and what it would have built are worth far more. Look for a big effect for minimal effort; the reverse shows a lack of judgment that holds back promotion.

> if it takes more resources then you'll save that shows a lack of

Source: [Principal Engineer Reveals How To Be Promoted FAST, 9:23](https://www.youtube.com/watch?v=kpK1YHq2iUg&t=563s)

### A/B test even big features to quantify their impact

*Sundas Khalid · method*

A feature costs money to develop and then to maintain; the A/B test lets you show, for example, that it brings in 200,000 dollars for 50,000 in operating cost, and justifies keeping it. She acknowledges that some teams overuse it, because PMs want to prove that their feature works and one experiment spawns others. At Amazon, a simple change of font color increased purchases.

> if operational cost is $50,000, we're actually making $200,000 from this feature.

Source: [High School Dropout to Google Principal: Sundas Khalid Makes More from Content Than Her Tech Salary, 20:02](https://www.youtube.com/watch?v=XvtuW0UN4aA&t=1202s)

### On product teams, the real challenge is product-market fit

*Kun Chen · opinion*

At Facebook the infrastructure (cache, databases) already exists. The difficulty is knowing which features will be adopted and useful, which led him to talk with game developers and players (when, with whom, what privacy expectations).

> The product teams, they mostly deal with product market fit, right?

Source: [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 23:51](https://www.youtube.com/watch?v=q3ca41YIZjc&t=1431s)

### A three-party platform has to reconcile their interests

*Kun Chen · advice*

The platform, game developers and players have different concerns; you have to navigate across all three to find what works.

> These three parties, they have different concerns and we kind of have to like navigate across all three parties

Source: [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 28:15](https://www.youtube.com/watch?v=q3ca41YIZjc&t=1695s)

### At Amazon, a slow team had a process problem, not a skills problem

*Steve Huynh · anecdote*

People wanted to train a team with buggy code that was slow. After a week of observation: a deployment took days, with dozens of manual steps, hence batches of risky changes. Cost: two developer-weeks per month. Observe before building a solution.

> There wasn't a skills gap at all. It was a pain gap.

Source: [Why Hard Work Doesn’t Lead To Career Growth (And What Actually Does), 8:11](https://www.youtube.com/watch?v=Xa0Dcxd-qA8&t=491s)

### An Excel macro rather than a new system

*Steve Huynh · example*

At Prime Video, the engineers wanted ever more complex validation systems, but the operations teams preferred the Excel macros written for them, with a near-zero development cost.

> Don't build a new system when you can just do it in Excel.

Source: [The New Standard Work Rules to Survive the AI Era, 2:44](https://www.youtube.com/watch?v=5s5e-CVfKDw&t=164s)

### He automated a check that was already useless

*Steve Huynh · anecdote*

New to the team, Steve spent a few days automating the consultation of a dashboard required by a procedure, before discovering that this dashboard was already monitored: the procedure predated that and had not been removed.

> The SOP was created before that monitoring existed.

Source: [The New Standard Work Rules to Survive the AI Era, 3:50](https://www.youtube.com/watch?v=5s5e-CVfKDw&t=230s)

### Building without checking who uses it: six months for two users

*Carlos Arguelles · example*

A principal on his team at Google had built infrastructure supporting millions of TPS without knowing who used it; after telemetry, two people. Start from the customer need, not from the technology you want to build.

> Dude, you spent 6 months of your life working on something, don't you? Wouldn't know if somebody's getting any use out of it?

Source: [Why The Best Reinvent Themselves Every 2 Years | Carlos Arguelles, 47:21](https://www.youtube.com/watch?v=_ToZs0OVAUs&t=2841s)

### Building a platform on an assumption without talking to customers

*Kun Chen · anecdote*

For months the team built a games platform around score and leaderboard, inspired by the basketball game in Messenger, then imposed the SDK on developers without discussion. After the holidays, retention was very bad: turn-based or multiplayer games didn't fit into it (27:10). They removed the assumption, let developers decide what to publish, and it took off.

> We just like built things that we thought will will useful, will be successful. We assumed it's going to work.

Source: [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 26:37](https://www.youtube.com/watch?v=q3ca41YIZjc&t=1597s)

### A technically interesting project can fail on cost

*Steve Huynh · example*

Scout was not economically viable: each robot and its software cost too much compared with a human delivery driver. Chris adds that perceiving the sidewalk is very hard, and that the hardest part is not the last mile but the last 50 feet to the door.

> It's just a limitation of the situation.

Source: [EC2 Founding Engineer: The Career Decisions That Quietly Limit Your Future, 53:47](https://www.youtube.com/watch?v=frqiUkjxAOE&t=3227s)

## Sizing and architecting: simplicity, extensibility, organization

### Size for the next order of magnitude, not for infinity

*Steve Huynh · method*

At 1,000 users, ask what breaks at 10,000 and design for that: a system built for a future that never arrives costs time and money. With every design, ask what the next realistic level is and what exactly breaks.

> World-class engineers scale for the next order of magnitude, not for infinity.

Source: [5 Things World Class Software Engineers Do That You Don’t, 7:09](https://www.youtube.com/watch?v=i8xSpSwm-90&t=429s)

### The value of a solution also depends on how it gets through the organization

*Demetri Spanos · criterion*

An API design that avoids involving another team may cost 15 ms of latency but allow shipping two months earlier, with no buy-in to obtain. Seniors have a big advantage here: a junior can't know that getting a team's agreement will be a disaster if it helps nobody on that team get promoted.

> a solution is not mainly technical, but it's how it will thread through the organization

Source: [How Engineers Become Invaluable (AI Can't Do This), 1:04:24](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=3864s)

### Choose coding practices that withstand turnover and skill gaps

*Demetri Spanos · advice*

On a commercial team, people leave (promotion, firing, better offer) and skill is uneven: hiring 50 people inevitably gives you a spread. Patterns that an average developer can easily pick up are preferable, even if their internal quality is less elegant.

> any any coding practice you adopt has to deal with the fact that there's going to be a spread of talent and there's going to be churn on the team.

Source: [How Engineers Become Invaluable (AI Can't Do This), 51:14](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=3074s)

### Extensibility versus simplicity: both were right and wrong

*Steve Huynh · anecdote*

Steve leans toward the extensible option, which costs more time and buy-in. A senior principal he was at odds with told him you don't know where you'll be in a year or along which dimensions to extend, and that an overly generic object will end up breaking. Nobody has the definitive answer: it's a bet you have to own.

> I tend to be on the extensible side, which tends to take more time and more buy-in and all of that stuff.

Source: [I Coached an AWS Engineer From Mid-Level to Senior (Live), 26:34](https://www.youtube.com/watch?v=v3Pn71WQmOI&t=1594s)

### Alternate between a taste for craftsmanship and fast delivery depending on business need

*Demetri Spanos · opinion*

He has one mode where quality code interests him for its own sake, and one mode where you have to get a dashboard out before next week's investor presentation. For his clients, it's mostly the second.

> some dashboard out for the client because they have a presentation with their investors next week.

Source: [How Engineers Become Invaluable (AI Can't Do This), 49:04](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=2944s)

### Engineering priorities come from each person's background

*Demetri Spanos · anecdote*

His friend Casey comes from video games, closer to the creative side; he himself did AI at traditional companies and venture-backed startups, with other priorities. He explains their disagreements that way rather than by one of them being wrong.

Source: [How Engineers Become Invaluable (AI Can't Do This), 49:36](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=2976s)

### Invest early in infrastructure so you never have to put out fires

*Tuomas Artman · example*

Linear spent six months on a sync engine before any product, and anticipates its bottlenecks one to two years ahead. At Uber, a sloppy infrastructure overtaken by growth cost two years of firefighting, exhausted teams, then four years of rebuilding under load. The bet rested on a market already proven for 25 years.

> we know when things will going to will will we break so we have plenty of time to figure these things out

Source: [Why Promotions Can Quietly Kill Great Engineers, 24:56](https://www.youtube.com/watch?v=g8iO2Z-oJDY&t=1496s)

### Systems of the same type are conceptually identical

*Steve Huynh · opinion*

Orders, search, payment, video, microservices: the details change, the patterns are stable (a catalog ingests, cleans, matches, merges; a payment validates, authorizes, executes, handles failures). When changing teams at Amazon, he did not start from scratch: he learned the local names.

> The details, the details are always different.

Source: [If You Want To Learn Faster Than 99% of People Just Copy Me (From A Principal At Amazon), 8:19](https://www.youtube.com/watch?v=eawHgYNFn3Q&t=499s)

### The imaginary problem: a scale you'll never have

*Steve Huynh · example*

A team wanted to spend months on infinitely extensible schemas and multi-region failover for thousands of requests per second when it didn't have one. A new region had to be launched with a few functions. Instead of talking about hacking something together, he had them specify which dimension actually needed to scale.

> a version of the wrong problem I saw constantly at Amazon is the imaginary problem.

Source: [5 Things World Class Software Engineers Do That You Don’t, 6:36](https://www.youtube.com/watch?v=i8xSpSwm-90&t=396s)

### Don't over-engineer an internal tool

*Steve Huynh · example*

Example of what not to do: an admin tool to restart your servers with 17 layers of tests, a nice interface and a deployment in three regions, when a script on your machine would have been enough in 10 minutes. Treating everything at a global level yields diminishing returns and wastes money.

> it's just a waste of money like you're throwing it in the garbage

Source: [Why This Amazon Director Walked Away From Everything at 42 | Dave Anderson, 18:48](https://www.youtube.com/watch?v=AJq-bo9tSCs&t=1128s)

### Jawbone: betting the whole company on a one-way door

*Steve Huynh · anecdote*

Valued at 4 billion thanks to Bluetooth headsets and speakers, Jawbone bet everything on connected wristbands: lack of testing, a 100 million recall, weak quality and margins, then the Apple Watch. Amazon instead makes many small bets, lets the failures die and doubles down on the successes.

> their big bet on wearables sunk the company they bet the farm on creating a new category

Source: [I Quit My $650k Job After Learning These 4 Things About Money, 7:43](https://www.youtube.com/watch?v=AIs9mQaerZE&t=463s)

### Extending a framework without depending on the data source

*Aaron · example*

Aaron had three problems to solve: a dataset format independent of storage and able to handle multimodal, an inference abstraction to plug in other endpoints and clients (including a streaming production endpoint), and a redesign of the data flow. The scientists wanted to evaluate multiple datasets and models.

> I had like three problems to solve. Had to generalize the data set format to be agnostic to where the data set's stored

Source: [I Coached an AWS Engineer From Mid-Level to Senior (Live), 17:42](https://www.youtube.com/watch?v=v3Pn71WQmOI&t=1062s)

### Choosing S3 file mode over FSx or homegrown chunking

*Aaron · example*

To load large data into a SageMaker job, Aaron compared his own chunked download algorithm, FSx for Lustre (powerful but expensive) and S3 file mode. He went with the last one: cheaper, sufficient performance, no chunking code to maintain. He then wrote a document and passed on the method.

> Ended up going with S3 file mode just cuz it was cheaper than FSx. We didn't need the performance there and we didn't have to write our own algorithm.

Source: [I Coached an AWS Engineer From Mid-Level to Senior (Live), 19:26](https://www.youtube.com/watch?v=v3Pn71WQmOI&t=1166s)

### EC2 was born from the religion of APIs: putting an API in front of infrastructure

*Chris Brown · anecdote*

EC2 came from a small group of engineers who were playing "what if", at the time when Amazon had just adopted service-oriented architecture. Putting an API in front of infrastructure made it possible to solve two problems at once. The first two years or more were developed in a small office in Cape Town, with little contact with the leaders in Seattle.

> So it's kind of natural to say, "Well, what if we could put an API in front of infrastructure and solve two problems at once?"

Source: [EC2 Founding Engineer: The Career Decisions That Quietly Limit Your Future, 13:12](https://www.youtube.com/watch?v=frqiUkjxAOE&t=792s)

## Running a project: ambiguity, scope, deadlines, slack

### Distinguish difficult work from complex work

*Steve Huynh · method*

Difficult: you know what to do, it takes a long time, and working more helps. Complex: you do not know where to start, and working more makes things worse. You then have to first remove the ambiguity to get a list of things you know how to do.

> If your work is challenging, but you know exactly what to do to complete it, that's called difficult work.

Source: [Once You Understand This, You'll Stop Working Hard, 10:24](https://www.youtube.com/watch?v=Ocr0bdB1d9M&t=624s)

### Late project: the three levers are scope, resources and date

*Steve Huynh · method*

Faced with a deadline at risk there are only three levers: cut scope, add people and resources, or move the date. This is basic project management expected of a senior. Added resources have a ramp-up time; if they do not arrive in time and the date is fixed, only scope remains: ask what is truly indispensable and what can follow right after as a "fast follow." A good project manager is proactive, says frankly which levers they are pulling and how far, and uses the calendar to determine the launch date. A bad one moves none of them and uses an aggressive date to make people work, which exhausts them and drives them away.

> if you can't add resources in time and you can't move the date, the only thing is to cut scope

> you can only do a combination of three things you can cut scope you can add more people and resources to the project or you can move the date

> you can cut scope you can add more people and resources to the project or you can move the date

Sources: [I Coached an AWS Engineer Senior to Staff (Live), 39:25](https://www.youtube.com/watch?v=QbFgSk70Or0&t=2365s); [How To Deal With Toxic Coworkers, 6:37](https://www.youtube.com/watch?v=gd_q_evF6QI&t=397s); [What Makes A Great Product Manager?, 0:39](https://www.youtube.com/watch?v=sglsqMSHkeA&t=39s)

### Estimates converge in software development, not in research.

*Steve Huynh · opinion*

In development, with practice, the gap between estimate and actual narrows. In research, you never know when the next breakthrough will come. Explaining this difference can shed light on why estimation is hard for someone coming from science.

> Software development like you do enough software and then you get a good like over time your estimate and the actual should converge.

Source: [I Coached an Amazon Engineer From Mid-Level to Senior (Live), 1:03:47](https://www.youtube.com/watch?v=2_HxguGi3Ek&t=3827s)

### Plan for slack and schedule backward from a fixed date

*David Markley · method*

Without slack, every failure becomes a crisis: you cut features or QA, or you take evenings and weekends. For a fixed date (the Olympics), backward planning: start from the date, list what needs to be done over 6 to 12 months and set aside 2 months of hardening at the end. This reserve absorbs new product ideas and delays from other teams; you also need to know how to say no. This is not padding estimates: too much slack is waste.

> it's really important to have slack because otherwise any failure immediately becomes a crisis.

> we backwards plan from, you know, 6 months to a year beforehand

Sources: [Why Quiet Engineers Stay INVISIBLE (And How to Fix It), 53:53](https://www.youtube.com/watch?v=RhGbvprFzGw&t=3233s); [Why Quiet Engineers Stay INVISIBLE (And How to Fix It), 53:53](https://www.youtube.com/watch?v=RhGbvprFzGw&t=3233s)

### Slack is mostly useful at large scale

*David Markley · opinion*

Amazon rejects the word to push people to deliver, and David understands. But the bigger the effort and the more components to coordinate, the more slack you need; for a single two-pizza team it makes little sense.

> the larger the effort, the more you need slack.

Source: [Why Quiet Engineers Stay INVISIBLE (And How to Fix It), 1:01:32](https://www.youtube.com/watch?v=RhGbvprFzGw&t=3692s)

### Recursive inversion to get started when you're stuck

*Steve Huynh · method*

Instead of "how do I do it?", ask "how can I be sure not to do it?", then invert each answer to get the first steps, and repeat. Example: to lose weight, "how do I gain weight?" (junk food, eating at all hours, not counting). He used it with a client who had nothing to present at a leadership review, starting from "what would be boring?".

> The quintessential example is I don't know how to lose weight, so you invert.

Source: [Things You Should Never Say at Work (Top 1% Career Advice), 3:49](https://www.youtube.com/watch?v=q5oD3hxNTn8&t=229s)

### Deliver fast by controlling scope, without sacrificing quality

*Kun Chen · method*

Start very scrappy with the existing building blocks, don't reinvent the wheel or spend 2 weeks on a detail that is interesting but not very useful. Deliver something useful quickly and gather feedback.

> I typically start very scrappy, use whatever existing building blocks that already there

Source: [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 14:51](https://www.youtube.com/watch?v=q3ca41YIZjc&t=891s)

### Show a first version to a few people and iterate

*Kun Chen · method*

For his tool, he built a first version, showed it to a few people, gathered what was useful or needed changing, then did several iterations. Sometimes the feedback is that it isn't as useful as you hoped.

> I built the first version, I showed it to a few people and those people gave me some feedback

Source: [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 15:57](https://www.youtube.com/watch?v=q3ca41YIZjc&t=957s)

### Use AI to prototype the projects just below the line

*Demetri Spanos · method*

After committing to the 10 priorities, prototype projects 11, 12 and 13 to see whether it changes the decision. AI moves each stage up a notch: a coffee chat becomes a clickable draft, the draft a prototype, the prototype a pillar with side features. This pushes back how far down the list you capture value with the same people.

> we're going to build prototypes of 11, 12, and 13 just to see whether that changes our minds

Source: [What Senior Engineers Are Actually Doing About AI, 1:08:55](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=4135s)

### The research spike: throwaway code to understand

*Steve Huynh · method*

For recurring billing with a poorly documented vendor, he wrote no production code for two weeks, only a throwaway prototype to get a test payment through in sandbox. He deleted it, then wrote the integration with tests in 4 hours. The criterion: if you cannot explain it to a junior, you are not ready to write production code.

> The goal is to write trash code that proves that you understand how the system works.

Source: [Shipping Faster Without Working Harder (Here’s How), 7:43](https://www.youtube.com/watch?v=gZv6QSUZNQg&t=463s)

### Coding against an API that doesn't exist yet

*Steve Huynh · example*

Instead of waiting for the other team's design document, he wrote the client, defining the contract he wanted, and ran it. The delivered API differed a little, small adjustments, but his code revealed problems the very day it went live. About two weeks saved.

> I wrote the client code assuming the API already existed. I defined the contract that I wanted and I tried to run it.

Source: [Shipping Faster Without Working Harder (Here’s How), 3:50](https://www.youtube.com/watch?v=gZv6QSUZNQg&t=230s)

### Hardening spared his team the on-call nights

*David Markley · anecdote*

Thanks to the time spent strengthening the code, his team was not the one up at 2 a.m. and could devote itself to more features.

> we were not the team that had to be up at 2:00 a.m. all the time.

Source: [Why Quiet Engineers Stay INVISIBLE (And How to Fix It), 1:02:06](https://www.youtube.com/watch?v=RhGbvprFzGw&t=3726s)

### As a junior, he made a batch process worse by putting more hours into it

*Steve Huynh · anecdote*

He had to handle failures: the whole batch is bad, one item fails, retry everything or only one with tracking of the partial state. Each case handled revealed two more, and the delivered result simply stopped and alerted a human. It took an entirely different approach.

> When a batch had trouble, it just stopped and alerted a human.

Source: [Once You Understand This, You'll Stop Working Hard, 11:33](https://www.youtube.com/watch?v=Ocr0bdB1d9M&t=693s)

### On a two-year project, he held several roles at once

*Ahmed · anecdote*

On it Ahmed was a senior engineer, tech lead and backup project manager, working with a technical product manager to align the other teams he depended on. This combination of roles is what makes him choose this project as his best story.

> I had to play multiple roles.

Source: [I Coached an AWS Engineer Senior to Staff (Live), 42:41](https://www.youtube.com/watch?v=QbFgSk70Or0&t=2561s)

## Design, reviews and an engineer's responsibilities

### Produce an excellent design document in two to three weeks

*Steve Huynh · example*

To improve at system design, take the lead on an important design document and have it reviewed by seniors and principals. With 2 to 4 hours a day: study the related systems and concepts, find examples of well-written documents by others, have your team review drafts and incorporate the feedback. This yields an excellent document in two to three weeks, provided you do not clutter your calendar again.

> if you spend two to four hours a day on it by doing research on related systems and concepts finding examples of well-written documents by others

Source: [How I Have Time For Everything (From A Principal At Amazon), 6:07](https://www.youtube.com/watch?v=c3pzcV9yi24&t=367s)

### Teams rarely fail because of badly written code

*Dave Anderson · opinion*

When there is a code problem, it most often comes from a bad design or bad requirements. The manager must understand the plan and the designs, not write the code. In 12 years, he looked at only one of his teams' code reviews, interns aside, and it was as a joke.

> I think teams almost never fail anywhere because their code was written poorly.

Source: [Why This Amazon Director Walked Away From Everything at 42 | Dave Anderson, 21:34](https://www.youtube.com/watch?v=AJq-bo9tSCs&t=1294s)

### Get the design reviewed in the design phase, at worst before launch

*David Markley · advice*

The review should take place before the work; in practice David has often seen it two weeks before delivery. You can do both: a review at the start, then one before launch, early enough to assess what can break.

> really should be doing that in the design phase

Source: [Why Quiet Engineers Stay INVISIBLE (And How to Fix It), 14:43](https://www.youtube.com/watch?v=RhGbvprFzGw&t=883s)

### Learn the house style: your change should blend in with the others

*Steve Huynh · advice*

Just as a law firm has its way of writing, a team has its steps, its way of testing and deploying. Code that passes the tests but skips these steps is sent back, and the team blames the misunderstanding on you. AI adapts poorly to these habits.

> you want your change to be indistinguishable from all of the other changes that are there.

Source: [If You're Worried About Layoffs in 2027, Watch This, 10:00](https://www.youtube.com/watch?v=7jKH8ROESz0&t=600s)

### Approving a PR means putting your name on it

*Steve Huynh · opinion*

Code review spreads responsibility; a rubber stamp signs off on unread code. Only a human can judge whether the change fits the system and solves the customer's real problem. Agents speed up writing, but review doesn't keep up.

> So a rubber stamp just puts your name on code that you didn't read.

Source: [5 Things World Class Software Engineers Do That You Don’t, 10:27](https://www.youtube.com/watch?v=i8xSpSwm-90&t=627s)

### Ignoring a principal's advice, then invoking their approval

*David Markley · anecdote*

David has seen teams come back only when things go wrong, saying "you signed off", when they had not closed the loop or applied the suggestions. The principal then has to defend themselves.

> usually it ends up being, I gave you the feedback, you didn't close the loop.

Source: [Why Quiet Engineers Stay INVISIBLE (And How to Fix It), 15:15](https://www.youtube.com/watch?v=RhGbvprFzGw&t=915s)

### Securing your system is not enough: also check the dependent teams

*David Markley · anecdote*

After the question about scaling, the team protected its own systems but did not work with the other teams to keep theirs from going down. David acknowledges it as a miss.

> What we didn't do bluntly was work with the other teams to make sure that their systems didn't fail.

Source: [Why Quiet Engineers Stay INVISIBLE (And How to Fix It), 29:06](https://www.youtube.com/watch?v=RhGbvprFzGw&t=1746s)

### In big companies, specialization dilutes individual impact

*Steve Huynh · opinion*

You no longer work on the application but, for example, on its startup to gain 100 ms, at the cost of enormous work. It becomes hard to show your own impact.

> it's a tiny piece of a much broader thing that you're giving out to folks.

Source: [How NeetCode Turned Two Months of Hell at Amazon Into a Million-Dollar Business, 24:30](https://www.youtube.com/watch?v=LLUldqkvS6g&t=1470s)

### Software has no engineer title with legal liability

*Chris Brown · opinion*

In physical engineering, "principal engineer" is a licensed title: you need experience, exams, and you sign the plans, taking on liability. Software never had that; at Amazon, people joked about the "approved by a principal" stamp.

> our side of the industry has never really had that.

Source: [EC2 Founding Engineer: The Career Decisions That Quietly Limit Your Future, 26:19](https://www.youtube.com/watch?v=frqiUkjxAOE&t=1579s)

## Fundamentals, code quality and performance

### Understand at least one level below the one you work at

*Demetri Spanos · method, advice*

Intuition about how a system behaves comes from an understanding located at least one level below the one you work at. In Python, this means knowing the behavior of the interpreter, the native data structures, the memory consumption of a dict versus a list. This intuition is most useful where the effect of a choice (rewriting in Go or Rust) is impossible to measure strictly.

> that's coming from you having an understanding that's at least one level below wherever you're working.

> that's coming from you having an understanding that's at least one level below wherever you're working.

Sources: [What Senior Engineers Are Actually Doing About AI, 9:54](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=594s); [Do Engineers Actually Need to Understand AI Code?, 2:12](https://www.youtube.com/watch?v=UqXg5l-8VZY&t=132s)

### A good programmer is recognized by refusing to let slide what they don't understand

*Casey Muratori · criterion*

Muratori looks at whether the person notices details, gets stuck on an unsatisfying explanation and is not content with the box checked to pass code review: they want to know whether the code is really good and how it works. Even if not strong yet, such a person has a good chance of becoming so, because never letting anything slide creates a loop of progress. Most just want to finish or impress.

> they're gonna have that feedback loop of never letting it slide. And when you never let it slide, you just get better and better and better

Source: [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 18:51](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=1131s)

### Know how your code runs on the CPU, at a minimum

*Casey Muratori · advice*

To approach a programming problem, you must at a minimum know how the code you write will be executed by the processor. Today a few bad decisions or habits are enough to make software horribly slow: there are performance cliffs that are easy to fall off.

> at a minimum you have to be aware of how what you are writing will be executed on the CPU

Source: [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 23:52](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=1432s)

### Small changes in reasoning avoid performance losses with no extra work

*Casey Muratori · advice*

A function that is catastrophic with dynamic dispatch, especially in a loop, becomes fine with static dispatch. Programmers do not necessarily have to work much more: they just need to know the difference.

> they don't necessarily have to do a tremendous amount more work. They just have to know the difference between those.

Source: [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 26:37](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=1597s)

### "Clean code" rules (small functions, polymorphism) can keep the compiler from optimizing

*Casey Muratori · opinion*

The cost of a virtual function alone is low if the CPU predicts the branch. The problem comes from accumulation: small methods, virtual getters and setters and late binding atomize the code, and the compiler can no longer reduce the whole stack to a simple operation. Switching to static dispatch, where the type is known, makes the same code fast, especially in a loop, without much more work. Muratori specifies that he is not defending sloppy code or the refusal of layers.

> they atomize the code up so that the compiler can't look at that whole thing

Source: [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 25:33](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=1533s)

### The goal is good software, not a "clean code" label

*Casey Muratori · opinion*

He accepts layers and does not dispute what each person calls clean code, which may coincide with what he finds good. His criticism targets certain rules canonized under the name of "clean code", some of which he considers ill-founded.

> I mean, the easiest way to say it is I want good software to the extent that we can figure out how to do it.

Source: [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 22:46](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=1366s)

### At large scale, gaining 2 to 3% on performance is real money

*Steve Huynh · opinion*

For lack of time, people often preferred to increase AWS spend and scale horizontally. Yet profiling reveals gains (dependencies to remove, number of threads, log writing) that are worth a lot on large fleets. For Amazon's advertising teams, a request not processed within the latency budget is lost revenue.

> save like a marginal 2 to 3% on performance

Source: [A Month of Dev Work in 90 Minutes With Arjay McCandless, 48:01](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=2881s)

### Have the agent do the profiling and keep the decision

*Arjay McCandless · advice*

Many developers were hesitant to do in-depth profiling. The agent can install the observability tools, find what is consuming CPU and give the high-level results; the developer decides what to do.

> it'll just give you the high-level results and you as a developer can make the decisions around that

Source: [A Month of Dev Work in 90 Minutes With Arjay McCandless, 47:27](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=2847s)

### Juniors: be very good at your craft by building a lot

*Kun Chen · advice*

The advice differs between junior, mid-level and senior. For a junior, the foundation of everything is being good: build lots of things that interest you and are fun.

> be really good at what you do. It's very important. That's the foundation of everything else.

Source: [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 51:02](https://www.youtube.com/watch?v=q3ca41YIZjc&t=3062s)

### Aim for 90th percentile execution instead of just checking off the task

*Steve Huynh · advice*

At a big company you work on a tiny surface area (shaving 10 ms off the load time of Instagram Android), which requires understanding it in depth. Steve suggests making a game of it, finding out what a 90th percentile implementation looks like (54:19) and aiming for it.

> Instead of thinking of like a task as this sort of checkbox that you get done.

Source: [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 54:19](https://www.youtube.com/watch?v=q3ca41YIZjc&t=3259s)

### A chore signals something to understand or to eliminate

*Casey Muratori · method*

For him, 99% of the pain in software development is self-inflicted, like 17 package managers that break every five days. Rather than having an AI automate them, get rid of them; and if the C language is getting in the way, ask why and design something better.

> like 99% of it's self-inflicted.

Source: [Casey Muratori Doesn’t Care About AI (Here’s Why), 1:22:37](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=4957s)

### Performance is once again a topic people talk about

*Casey Muratori · opinion*

Five years earlier, he would have named it as the most underrated topic; he judges that this battle is being won because many people talk about it now.

> 5 years ago, I would have said performance, but I think we've actually been sort of winning that war.

Source: [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 47:03](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=2823s)

### Programming had become painful before AI

*Steve Yegge · opinion*

You accomplish much more than before, but getting a basic thing done takes much more work: setting up a web application involves a host of competing frameworks and dependencies.

> the amount of work that you have to do to get something basic done today is much higher

Source: [Vibe Coding Is The Only Future - Steve Yegge, 46:17](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=2777s)

### Compressing a 9 GB index to 400 MB by looking at the data

*Kun Chen · example*

Machine memory was limited and expanding it was expensive. By analyzing the data, he saw, for example, many bits used for numbers never greater than 256, and compressed massively.

> The way I solved it was by like looking at the data that is being loaded and identifying patterns

Source: [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 21:01](https://www.youtube.com/watch?v=q3ca41YIZjc&t=1261s)

### Unsellable single seats: a fragmentation problem like in memory allocation

*Steve Huynh · example*

Some sales leave lone seats that nobody wants, while customers ask for adjacent spots. After research, Steve related it to malloc: fragmentation is not a solved problem, it depends on the frequency and size of the requests. Bringing such a problem yourself shows depth in an interview.

> it's very similar to Maloc.

Source: [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 39:49](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=2389s)

### The agent still misses some recent best practices: you have to keep a high-level eye

*Arjay McCandless · example*

Two cases he experienced: too many workers relative to the cores, with poor FastAPI performance (the agent later profiled it and found it), and a Java API without virtual threads, even though they are very important with modern Spring Boot. He assumes that training on old code causes practices that are two to three years old to be missed.

> there's still some stuff like that, especially with newer features of older frameworks

Source: [A Month of Dev Work in 90 Minutes With Arjay McCandless, 16:43](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=1003s)

### Rust won't replace C and C++, and no massive return to performance

*Casey Muratori · opinion*

Prediction game: C and C++ will stay (COBOL is still running), AI-generated video game assets will increase without necessarily being liked, and the mass return of performance-oriented programming won't happen, even though he would like it to.

> I think it's pretty hard to replace C and C++

Source: [Casey Muratori Doesn’t Care About AI (Here’s Why), 1:18:44](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=4724s)

## Debugging and diagnosing

### A well-defined problem is 80% solved.

*Steve Huynh · opinion*

Once you have gone from unknown unknowns to known unknowns (here an undocumented behavior when an empty set is returned), you can ask the company's community of experts how to solve it. In an interview story, it is a valid path: finding the cause without knowing how to fix it, then rallying the right people.

> I think the reality is that like a problem defined is 80% solved.

Source: [I Coached an Amazon Engineer From Mid-Level to Senior (Live), 43:19](https://www.youtube.com/watch?v=2_HxguGi3Ek&t=2599s)

### Debugging is very underrated

*Steve Yegge · opinion*

The newer generations use prints rather than debuggers, which sometimes work better.

> the newer generation, they don't use debuggers. They use print statements.

Source: [Vibe Coding Is The Only Future - Steve Yegge, 49:00](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=2940s)

### As you detach from the code, you will need to triangulate better to find bugs

*Steve Yegge · advice*

Some are detectives able to simulate execution in their head. The further you get from the code, the more this bug-locating skill will have to improve.

> as you become more and more detached from the code, you're going to have to get better and better and better triangulation skills

Source: [Vibe Coding Is The Only Future - Steve Yegge, 50:04](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=3004s)

### Changing five things at once: the outage disappears and nobody knows why

*Steve Huynh · anecdote*

On call at Amazon, the juniors would try five things at once, and the person paged next would start over. Same flaw today when you paste errors into an AI and accept a batch of changes.

> Keep doing that over and over and the error clears, but no one knows what cleared it or if something else broke the process.

Source: [If You're Worried About Layoffs in 2027, Watch This, 5:37](https://www.youtube.com/watch?v=7jKH8ROESz0&t=337s)

### Result of Drew's investigation: badly tuned default parameters, once fixed, gave a 20x gain and a publication.

*Drew · example*

A query with no data in a new country received generic results that were poorly re-ranked by a super ranking step. He read a paper on KL divergence to transfer a signal from an existing distribution, then tuned the default parameters: about 20 times more problems solved, including unreported ones, a method reused in other countries.

> we had like a 20x improvement of like the problems that we ended up solving

Source: [I Coached an Amazon Engineer From Mid-Level to Senior (Live), 32:59](https://www.youtube.com/watch?v=2_HxguGi3Ek&t=1979s)

## Product quality and zero bugs

### In a crowded market, the only strategy is quality

*Tuomas Artman · opinion*

Facing hundreds of competitors and the cost of migration (integrations to redo), you need a product that is not a little better but ten times better, to the point that customers are afraid of missing out. Quality covers the product, the design and the interaction.

> The only way for us to win is quality. Build a product that is just simply better.

Source: [Why Promotions Can Quietly Kill Great Engineers, 26:02](https://www.youtube.com/watch?v=g8iO2Z-oJDY&t=1562s)

### A culture of quality can't be added after the fact

*Tuomas Artman · opinion*

When the product enters an existing market, the minimum product must already be good enough for people to migrate. A company cannot easily become quality-conscious with hundreds of engineers who are not: you have to hire for that from the start.

> It's hard to do after the fact. You have to hire for that.

Source: [Why Promotions Can Quietly Kill Great Engineers, 28:15](https://www.youtube.com/watch?v=g8iO2Z-oJDY&t=1695s)

### Zero-bug policy: pay off the debt once, then fix immediately

*Tuomas Artman · method*

Bugs appear at a constant rate: fixing them as fast as they arrive with a large stock costs as much as fixing them with no stock. Linear spent three to four weeks doing only bugs, and has held at zero since. Every incoming bug becomes top priority, which pushes toward better testing.

> isn't it better to pay a bit up front and the cost isn't really that high to just decrease that bug count to zero

Source: [Why Promotions Can Quietly Kill Great Engineers, 29:53](https://www.youtube.com/watch?v=g8iO2Z-oJDY&t=1793s)

### The hard part is not issue tracking but project management

*Tuomas Artman · opinion*

An issue tracker can be "vibe coded". The difficulty is the mass of features, the flow of data and the many integrations (Salesforce, Intercom, bug tracking) that turn customer feedback into projects and actionable tickets.

> You certainly can vibe code an issue tracker that you can do. Um but linear is not an issue tracker anymore.

Source: [Why Promotions Can Quietly Kill Great Engineers, 31:00](https://www.youtube.com/watch?v=g8iO2Z-oJDY&t=1860s)

### A bug fixed in 12 hours amazes the customer

*Tuomas Artman · figure*

When a customer reports a bug and 12 hours later receives an email saying to refresh, they are delighted, and that is part of the product's quality.

> when they report a bug and you know 12 hours later that bug is fixed

Source: [Why Promotions Can Quietly Kill Great Engineers, 30:26](https://www.youtube.com/watch?v=g8iO2Z-oJDY&t=1826s)

## Tech debt, migrations, rewrites and continuous deployment

### A poorly designed API with 150 clients: the real cost is the migration

*Arjay McCandless · anecdote*

An incompatible V2 only delivers its gains once the old version can be removed, so once all the clients have migrated. That blocker is what kept the debt frozen, not writing the new API.

> it was a poorly designed API.

Source: [A Month of Dev Work in 90 Minutes With Arjay McCandless, 38:41](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=2321s)

### Migrate a database with active users in several phases, with no downtime

*Arjay McCandless · method*

The answer depends on the number of active users, but one minute of unavailability is still very serious. He would do two or three phases: both databases in parallel, verification that the data is synchronized, then cutover.

> A minute of downtime is terrible, right?

Source: [A Month of Dev Work in 90 Minutes With Arjay McCandless, 36:59](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=2219s)

### Keep the old database after a migration and only delete it by hand

*Arjay McCandless · advice*

The agent kept the DynamoDB table and set it to not be deleted. Deletion is then done deliberately in the console, by typing the table name. Steve considers this a healthy practice.

> It mentioned it kept the DynamoDB table and it's set to not delete.

Source: [A Month of Dev Work in 90 Minutes With Arjay McCandless, 45:15](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=2715s)

### Rebuilding a critical system hides traps

*Aneesh Chopra · opinion*

Third-party ecosystems, professional services, runtime behaviors the company depends on and that only one isolated engineer has known for 20 years: a coding agent guesses them very poorly. Why take the risk?

> Very hard to kind of infer all of those things with a coding agent, and why would you do it?

Source: [The New Career Map for Software Engineers, 29:45](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=1785s)

### Without CI/CD, an organization is doomed in the age of agents

*Arjay McCandless · opinion*

At today's development speed, not deploying continuously stacks up features: after two days, you ship 100 changes at once in a cascade, which isn't sustainable. CI/CD is also a prerequisite for large-scale automated migrations.

> CICD is a must have. If you don't have it in your org, you're cooked.

Source: [A Month of Dev Work in 90 Minutes With Arjay McCandless, 40:22](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=2422s)

### Will technical debt still be an issue when product complains about slowness?

*Steve Huynh · question*

Steve objects that "we've accumulated debt" isn't a good answer to a product manager who asks why we aren't moving faster, and asks whether we could have AI plan and pay down that debt while we sleep. Arjay thinks so.

Source: [A Month of Dev Work in 90 Minutes With Arjay McCandless, 37:34](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=2254s)

### Getting off Oracle at Amazon was very painful

*Steve Huynh · anecdote*

Amazon, an emblematic Oracle customer, ran a multi-year program to free itself from it, with a great many databases to migrate without data loss or breakage in production. In their view it is an excellent use case for coding agents.

> we at Amazon there was a multi-year very painful

Source: [The New Career Map for Software Engineers, 31:26](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=1886s)

### Selling CD to VPs with hygiene as the only argument was hard

*Steve Huynh · anecdote*

Steve was driving continuous deployment across thousands of pipelines at Prime Video. The VPs asked what the investment would return compared with new features, and he had little better than "it's the hygienic thing to do and it will let us scale." He notes that agentic development is now pushing everyone toward CI/CD.

> I didn't really have a good answer other than like it's the hygienic thing to do.

Source: [A Month of Dev Work in 90 Minutes With Arjay McCandless, 39:46](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=2386s)

## Reliability, operations and incidents

### Big incidents come from several aligned flaws; the real fault is not learning

*Steve Huynh · opinion*

They rarely have a single person or error as their cause: it is the Swiss cheese model. In a complex system errors are inevitable, and each incident is a chance to make systems, processes and teams more robust, which Amazon's blameless culture allows.

> they're usually the result of multiple small gaps in the system lining up perfectly

Source: [Two Pieces of Code That Nearly Got Me Fired From Amazon (Principal Engineer), 12:50](https://www.youtube.com/watch?v=IwFYaDuiqsk&t=770s)

### Distributed systems remain hard: GitHub's outages come from a multiplied load

*Guest (name unknown); Arjay McCandless · opinion*

Availability and distributed systems are not solved the way code is: amounts of data to transfer, network, machines that must behave the same way. That is why the rare distributed systems engineers are very well paid. The volumes of repositories, commits and pushes have exploded: at Amazon, one commit a day put Arjay in the top 5% of his organization, today he makes 30 to 40 a day. GitHub was not designed for that, and he does not believe its developers are shipping slop. Facing an order-of-magnitude change, teams are working to multiply their capacity by 10 with sometimes limited compute resources. The guest thinks GitHub will survive, but that competitors will emerge.

> there's a reason why people with the title distributed systems engineer, which is few, but are very well compensated. (Guest (name unknown))

> I think they're working very very hard to 10x their scalability (Guest (name unknown))

> availability is and distributed systems on the whole are still a very complex beast. (Arjay McCandless)

Sources: [Why hasn't AI availability been solved yet?, 0:00](https://www.youtube.com/watch?v=4mq9Atkh_h8&t=0s); [Why hasn't AI availability been solved yet?, 1:06](https://www.youtube.com/watch?v=4mq9Atkh_h8&t=66s); [A Month of Dev Work in 90 Minutes With Arjay McCandless, 1:30:37](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=5437s)

### Outages come first from system design

*Kun Chen · opinion*

Purely human organizations (Facebook, AWS) went down too. AI may amplify the weaknesses but isn't the cause; limit the blast radius, use feature flags and A/B tests before a large-scale rollout (1:27:18).

> I think it's really uh about how we establish our systems in a way where these outages and blast radius can be minimized.

Source: [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 1:26:46](https://www.youtube.com/watch?v=q3ca41YIZjc&t=5206s)

### A poison pill order could have been stopped in five places

*Steve Huynh · method*

Input validation (front and back) and quantity limits; a dead letter queue for messages that fail too often; memory limits and circuit breakers with automatic restart; a real test environment; service isolation (partitioning the fleet so that half the orders go through, which also makes it possible to find the culprit by bisection). Each team took its share without blaming.

> we identified at least five different places where this could have been prevented

Source: [Two Pieces of Code That Nearly Got Me Fired From Amazon (Principal Engineer), 11:12](https://www.youtube.com/watch?v=IwFYaDuiqsk&t=672s)

### The hardest part of monitoring is having reliable alarms

*Steve Huynh · opinion*

The constant struggle: a noisy alarm, or one that should have gone off and didn't. You should be able to ask the agent to verify that an alarm really does fire when CPU goes up and that the data actually arrives among 200 metrics.

> constant struggle is like a noisy monitor

Source: [A Month of Dev Work in 90 Minutes With Arjay McCandless, 53:00](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=3180s)

### The log level is a tradeoff every team learns the hard way

*Steve Huynh · anecdote*

At Prime Video, application logs were very noisy; cutting them down to errors and fatals meant losing observability during incidents, keeping them cost IO, and a default log level ends up filling the disk. Steve imagines a local classifier that would keep only the messages likely to be useful.

> At some point, everybody has run into this thing where it's like you deploy with like the default log level and then your disk fills up

Source: [A Month of Dev Work in 90 Minutes With Arjay McCandless, 49:41](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=2981s)

### Would an agent know to reuse the CDK dashboard constructs in a large codebase?

*Arjay McCandless · question*

Arjay wonders whether it would go find the in-house construct that already provides P50, P95, P99 and utilization. This ability to interpret a large company codebase remains an open question, impossible to demonstrate outside of one.

> open questions around how well it interprets a large-scale code base

Source: [A Month of Dev Work in 90 Minutes With Arjay McCandless, 52:27](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=3147s)

### Load test from a small EC2 instance with a lightweight script

*Arjay McCandless · method*

Arjay has a cheap instance created along with a small Go application that hammers the endpoint, to see the effect on the dashboard. Without specifics, the agent may choose another technology, sometimes an expensive one.

> I'll typically just have it spin up an EC2 instance and write a just lightweight go application

Source: [A Month of Dev Work in 90 Minutes With Arjay McCandless, 57:25](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=3445s)

### A public site has to protect itself from automated agent traffic

*Steve Huynh · example*

A member of his community, Cloud with Raj, discovered that most of his traffic was coming from automated sources, especially agents, and had to install heavy protection up front to stay online.

> most of his traffic was coming from automated sources, like specifically agentic sources.

Source: [A Month of Dev Work in 90 Minutes With Arjay McCandless, 55:13](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=3313s)

### Grant least privilege for permissions

*Steve Huynh · advice*

During an authentication and API integration, the temptation is to check everything to go fast; Devin restricted the permissions correctly, which Steve praises.

> the principle of least privilege.

Source: [Can Devin Actually Do Senior-Engineer-Level Work?, 4:59](https://www.youtube.com/watch?v=XLTM3HCzg0o&t=299s)

### The web never had a culture of waiting for a robust solution

*Casey Muratori · opinion*

The motto "move fast and break things" was taken seriously. So he isn't surprised that AI is being deployed at these companies before it is reliable, and that reviews by seniors are then imposed.

> it was never an industry that asked, "What is the like robust performance solution and we will only deploy when we have that."

Source: [Casey Muratori Doesn’t Care About AI (Here’s Why), 45:05](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=2705s)

### Code freeze at Prime Video: any change is a risk

*Steve Huynh · anecdote*

As a principal on the live events team, during the launch of major sports rights, he went through a fourth-quarter freeze: no code was allowed in, with the rights worth billions and trust at stake. Dozens of teams, in a service-oriented architecture, still asked to get through.

> no code is allowed into the system at all. Anytime there's a change, it's it's a risk.

Source: [Casey Muratori Doesn’t Care About AI (Here’s Why), 53:25](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=3205s)

### Prime Day failures reveal hidden couplings

*Steve Huynh · example*

When the retail site went down around 2018-2019, Prime Video went down too, revealing an unexpected coupling. About 30 COEs launched big re-architecture projects that would never have seen the light of day, for lack of urgency.

> we discovered all of this coupling.

Source: [EC2 Founding Engineer: The Career Decisions That Quietly Limit Your Future, 28:02](https://www.youtube.com/watch?v=frqiUkjxAOE&t=1682s)

### Amazon's October 2025 outage: a fragile Route 53 behavior

*Casey Muratori · example*

According to his reading (article, presentation and a test by a listener), updating an alias to a nonexistent name fails outright: creating the entry and then the alias works, the reverse order doesn't, unless you retry. A badly updated DNS made an API unreachable for many hours. Failing hard isn't always good for fault tolerance.

> small mistakes can lead to very big problems

Source: [Casey Muratori Doesn’t Care About AI (Here’s Why), 51:44](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=3104s)

### Load test sacrificed before Black Friday 2011: 8 hours of outage, then a tool used everywhere

*Carlos Arguelles · anecdote, example*

As a young tester at Amazon, Carlos prioritized his list and the load test of one component fell just below the line, the risk being judged low because the components scaled. They added thousands of hosts, which moved the problem to an undersized Oracle database that stored metadata: it went down, then the whole fleet with it, about 8 hours of outage. Lesson: adding machines can move the bottleneck, you have to check downstream dependencies before scaling horizontally. His director asked how to prevent this from happening again; he built TPS Generator, a generic load testing tool used by almost all Amazon and AWS pipelines. He is now a senior principal.

> of course, load testing was the thing that fell just just below the line.

> the Oracle database went down, and then the thousands of hosts that we had added to the fleet went down

> How are you going to prevent this from ever happening again?

Sources: [Why The Best Reinvent Themselves Every 2 Years | Carlos Arguelles, 6:05](https://www.youtube.com/watch?v=_ToZs0OVAUs&t=365s); [Why The Best Reinvent Themselves Every 2 Years | Carlos Arguelles, 7:45](https://www.youtube.com/watch?v=_ToZs0OVAUs&t=465s); [5 Things World Class Software Engineers Do That You Don’t, 7:43](https://www.youtube.com/watch?v=i8xSpSwm-90&t=463s)

### Chris locked himself out of EC2's only router by changing the firewall by hand

*Chris Brown · anecdote*

From Cape Town, he ran a script changing many firewall rules at once on EC2's only border router, located in Virginia, with very little network training. He locked everyone out, himself included, and someone had to physically plug into the router to repair it. You learn from this kind of mistake and do not make exactly the same one again.

> and locked myself out and everyone else out.

Source: [EC2 Founding Engineer: The Career Decisions That Quietly Limit Your Future, 30:46](https://www.youtube.com/watch?v=frqiUkjxAOE&t=1846s)

### The production database deleted by mistake at Opscode

*Chris Brown · anecdote*

Shortly after the launch of hosted Chef, a team member who was debugging pointed their terminal at the wrong machine and deleted the production database. Everyone who has run large services has outage stories of this kind.

> pointed their, you know, terminal at the the wrong machine and deleted the production database.

Source: [EC2 Founding Engineer: The Career Decisions That Quietly Limit Your Future, 33:32](https://www.youtube.com/watch?v=frqiUkjxAOE&t=2012s)

### Steve wiped a production table because of auto-commit

*Steve Huynh · anecdote*

He had turned on auto-commit because it was more convenient than typing the commit, with no automatic rollback safety net. An update overwrote everything and the Oracle database had to be rebuilt from a 7-day-old snapshot, on tapes. Until you have the scar, the good practice remains abstract and you tolerate the risk.

> we had to sort of like reconstruct everything from a 7-day old snapshot of the Oracle database that I dropped.

Source: [EC2 Founding Engineer: The Career Decisions That Quietly Limit Your Future, 34:04](https://www.youtube.com/watch?v=frqiUkjxAOE&t=2044s)

### A slip-up at Amazon modified 70 million rows in production

*Steve Huynh · anecdote*

In his early days, a small interface let people run arbitrary SQL against the production Oracle database, with rudimentary access control. Someone misclicked, the query was auto committed and overwrote the state of about 70 million rows; they had to own up to the business and restore from tapes.

> It auto committed everything, of course.

Source: [A Month of Dev Work in 90 Minutes With Arjay McCandless, 43:36](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=2616s)

### A badly written loop against SQS got him a call from the developer in the middle of the night

*Steve Huynh · anecdote*

While testing AWS services in beta to build a prototype of CloudWatch, he was checking the queue size in the inner loop. The SQS lead called him because of the traffic and had him move that check out of the loop, then went back to sleep.

> I got a call from the the lead SQS developer

Source: [A Month of Dev Work in 90 Minutes With Arjay McCandless, 1:15:17](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=4517s)

### During the Great Recession, Steve bet on quality and operations

*Steve Huynh · anecdote*

He wrote clean, tested code, brought down his team's tickets, joined serious incidents even when not on call and found the root causes of recurring problems. His pleasure: shipping code that keeps tickets from appearing.

> my favorite thing to do as an engineer is to check in code that stops tickets from getting cut in the first place

Source: [LAYOFFS Are Here - Are You Next?, 9:50](https://www.youtube.com/watch?v=67SDQQipZJc&t=590s)

## Coding with AI: understanding, verifying, staying accountable

### AI has multiplied the writing of code, not its verification or its operation

*Steve Huynh · opinion*

At Meta code changes increased by 220% in one year and major incidents by 40%. When a change was shipped every one or two weeks, everything could be verified; now each change has to be confirmed as doing what was intended without breaking something else.

> AI scaled the code writing. Checking it and running it are not scaling with AI right now.

Source: [If You're Worried About Layoffs in 2027, Watch This, 1:40](https://www.youtube.com/watch?v=7jKH8ROESz0&t=100s)

### You are responsible for the outcome: you can never blame AI

*Steve Yegge · advice*

AI is a collaborator, to be treated like a partner in pair programming, but it remains a tool. Blaming it amounts to blaming a hammer.

> it's a tool and you're responsible for the outcomes and you can't ever blame the AI for anything

Source: [Vibe Coding Is The Only Future - Steve Yegge, 30:27](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=1827s)

### Keep a mental model of the project with its control "knobs"

*Demetri Spanos · method*

The bad case: AI generated 100,000 lines and you do not know the subsystems, the database schema or the existence of microservices and services. The good case: you can say which components (for example three) the latency comes from, how to act on them, where to place a change and in which module to factor things out to differentiate two styles. Ask yourself which knobs and sliders you have in your mental model; as the owner, which levers you have to improve, control and adapt the system. This ties into Mitchell Hashimoto's whiteboard test, cited by Steve.

> what's your mental model of the project and what are the control surfaces

> What knobs do you have?

Sources: [What Senior Engineers Are Actually Doing About AI, 14:20](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=860s); [Do Engineers Actually Need to Understand AI Code?, 6:37](https://www.youtube.com/watch?v=UqXg5l-8VZY&t=397s)

### The proof that you understand a system: knowing how to aim your changes

*Demetri Spanos · criterion*

If you put a system on a whiteboard, it is to explain it to someone who wants to change it. The key is an understanding detailed enough to direct the modifications, rather than begging the LLM. He thinks that knowing where the internal decisions were made will remain valuable.

> having some kind of sufficiently detailed understanding of what's happening so that you can aim your changes in a reasonable way.

Source: [What Senior Engineers Are Actually Doing About AI, 14:52](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=892s)

### Whether or not to read AI code depends on personality and type of work

*Demetri Spanos · opinion*

He reads the code: in mathematical computation and in AI internals, a wrong minus sign or an integer instead of a float do not show up in the outputs. Among his clients, some generate 10,000 lines and read everything, a bit more slowly but much faster than by writing, while some very good friends settle for testing. In his view, it is more a matter of personality and nature of the work than of management policy.

> it really really matters if you get like a minus sign wrong or if you're multiplying by one as an integer

Source: [What Senior Engineers Are Actually Doing About AI, 12:07](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=727s)

### AI does not propose the right architecture to someone who doesn't know to ask for it

*Tuomas Artman · advice*

It implements what you ask but quickly goes off the rails without direction: it will build a simple HTML client with a REST API without suggesting a sync engine. You have to know the other options (websockets, synchronization) and ask for them, as for performance and UX. Designers and engineers remain necessary.

> it won't be suggesting a synchronization engine um to you like it will build a a simple HTML application

Source: [Why Promotions Can Quietly Kill Great Engineers, 40:53](https://www.youtube.com/watch?v=g8iO2Z-oJDY&t=2453s)

### Critical infrastructure is not something you "vibe code" without review

*Steve Huynh · opinion*

Non-technical people can produce applications, just as YouTube opened video to everyone, but the studios have not disappeared. For the core of a service like S3 or Azure, which runs the internet, coding by instinct without reviewing would make no sense.

> Do you really want to vibe code and not review like, the core infrastructure that runs the internet?

Source: [The Career Bet Every Engineer Must Make, 22:48](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=1368s)

### Code review bots now find what humans miss

*Philip Su · opinion*

About two and a half years ago at OpenAI, the review bots were noisy and full of false positives. Today one or two bots on GitHub flag a lot of things that a human reviewer had not thought of. Once that quality threshold is crossed, the norm flips.

> you will find that a lot of the things it brings up are things that you as a human reviewer genuinely did not think about.

Source: [The Career Bet Every Engineer Must Make, 23:20](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=1400s)

### Reduce the blast radius of outages in the face of generated code

*Steve Huynh · advice*

Steve doesn't claim to have a definitive answer: refactor the code and the architecture to limit the blast radius, and attach to the review the prompt used, which includes how to make sure production problems are avoided (1:22:50).

> there should be some refactoring of the code, refactoring of the architecture to reduce blast radiuses.

Source: [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 1:22:15](https://www.youtube.com/watch?v=q3ca41YIZjc&t=4935s)

### An agent allowed to push to production on its own puts the responsibility on those who gave it the keys

*Steve Huynh · opinion*

He doubts an AI deleted environments through a normal review: no reviewer, junior or principal, would approve that. If an agent had the right to ship on its own, someone approved that right, and the responsibility is human.

> that's on you. Because you gave him the keys to the kingdom.

Source: [Casey Muratori Doesn’t Care About AI (Here’s Why), 47:52](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=2872s)

### Large-scale AI changes can create more bugs than they fix

*Casey Muratori · opinion*

He hears complaints about codebases that are hard to maintain: fixing one bug by creating ten is a problem. He doesn't know when models will stop doing that.

> it doesn't necessarily create manageable codebases

Source: [Casey Muratori Doesn’t Care About AI (Here’s Why), 1:17:37](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=4657s)

### Not using an AI assistant for real coding work

*Casey Muratori · opinion*

The guest likes finding new ways of doing things and thinks he has to code himself to get there. If AI becomes capable of it, it will be able to do it without him. To the question of whether he uses an AI code assistant for real work, the answer is no.

> The thing that I like about programming is me figuring out a new way to do something.

Source: [Bullish or Bearish on AI Coding Assistants? "No.", 0:00](https://www.youtube.com/watch?v=eZCpM8qTnkw&t=0s)

### Typing and writing code were never the bottleneck

*Steve Yegge · opinion*

The debate about code as the bottleneck derails the conversation; it is like discussing how fast robot soccer players put on their shorts instead of the match.

> people need to stop talking about code being the bottleneck and typing typing was never the bottleneck

Source: [Vibe Coding Is The Only Future - Steve Yegge, 48:28](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=2908s)

### We build experiences, not code

*Steve Yegge · opinion*

In video games in 1991 people cared about polygons, whereas what counts is the expressions, the combat, the quests. The engineer must think about the experience they create with AI; this also makes you much more ambitious (he is relaunching his game Wyvern).

> We're not building code.

Source: [Vibe Coding Is The Only Future - Steve Yegge, 45:45](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=2745s)

### Software serves a product: is the unit the band or the drummer?

*Steve Huynh · opinion*

A reply to the drum machine analogy: the drummer mostly has to keep time for the band. Likewise, software serves a product, a team, an organization; there will always be better and worse developers, but what happens if nobody wants a drummer anymore?

> is the unit the band or is the unit the drummer

Source: [Casey Muratori Doesn’t Care About AI (Here’s Why), 9:55](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=595s)

### Generated code you don't understand costs you in debugging

*Steve Huynh · figure*

He cites a study by Uplevel according to which code written with Copilot increases bugs by 41%. Having whole systems written that you don't understand is risky: when it breaks, a competent human will have to fix it.

> actually increases bugs by 41% according to a study by uplevel

Source: [Is AI Going To Take Your Dev Job?, 1:37](https://www.youtube.com/watch?v=oAdDPtj0svc&t=97s)

### The vibe coding trap: a project that AI alone could no longer repair

*Steve Huynh · anecdote*

While adding features to his YouTube script tool, Steve would break the rest, ask the AI to fix itself and not look at the code. He had to go back to real engineering practices.

> because I didn't understand the code, I wasn't looking at it. I created a hot mess that I couldn't vibe code my way out of.

Source: [Can Devin Actually Do Senior-Engineer-Level Work?, 0:00](https://www.youtube.com/watch?v=XLTM3HCzg0o&t=0s)

### Going through pull requests remains the good practice, even alone

*Steve Huynh · anecdote*

The agent's dozens of pull requests made Steve a bottleneck. He wanted to be annoyed by it but acknowledges that it is the right way to do things and that he is the one with the bad habit of pushing every change blindly.

> I'm the one with the bad habit of yellowing every change.

Source: [Can Devin Actually Do Senior-Engineer-Level Work?, 5:31](https://www.youtube.com/watch?v=XLTM3HCzg0o&t=331s)

### Will AI make possible a complex system with no tech debt at all?

*Steve Huynh · question*

Steve cites Steve Yegge, who has been working on a game for 20 years and now sees, thanks to agents, how to empty a backlog that he used to triage according to what he would do before dying. He asks Demetri whether zero defects and zero debt becomes possible; Demetri answers that he is skeptical.

> is there a world, and I'd love to get your take on this, where with AI we can have a concept of a a piece of code, a defect-free system

Source: [What Senior Engineers Are Actually Doing About AI, 1:02:56](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=3776s)

## Working with agents and LLMs: architecture, tools, organization

### Modularity determines the use of agents

*Steve Yegge · advice*

Agents have a limited context: in a big monolith, the necessary information fills the window and leaves no room to think. He predicts, deliberately provocatively, the disappearance of companies that have never broken up their monoliths.

> modularity sits at the heart of it

Source: [Vibe Coding Is The Only Future - Steve Yegge, 31:00](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=1860s)

### Isolate AI in the pipeline and keep the rest in deterministic code

*Demetri Spanos · method*

Chain small isolated LLM computations, then process them with ordinary code (an approach Jev pushes further with structured data). This way you locate where quirks can occur and where quality control is needed; the rest is classic software engineering.

> you have isolated injection of AI into your pipeline and then deterministic ordinary code processing thing the rest of the way.

Source: [What Senior Engineers Are Actually Doing About AI, 1:17:54](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=4674s)

### Plugging an LLM with no structure into customers is a mistake

*Demetri Spanos · opinion*

Handling free-form customer messages with a general-purpose LLM invites problems, even if it is very easy to plug in. Steve and he cite the necessary guardrails, prompt injection, security flaws, customers who get the customer service bot to write code and a bad user experience.

> A fool's errand is using like unstructured LLM's to handle unstructured human input in a like in a business chat

Source: [What Senior Engineers Are Actually Doing About AI, 1:20:06](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=4806s)

### Don't burn a big model on a task that simple computation or a classifier does

*Steve Huynh · opinion*

Every prompt consumes a non-negligible amount of electricity, perhaps from a polluting source: asking an LLM 2 + 2 is the wrong way. Steve likes the idea of a classifier with predetermined decisions that returns a distribution and does not blow up the scope.

> The terrible way to do it is to load it up into these transformers

Source: [What Senior Engineers Are Actually Doing About AI, 1:19:00](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=4740s)

### If everything gets shipped, you need an experimentation system

*Aneesh Chopra · advice*

When every feature can be built, you have to know how to test it, decide what goes to production, expose it to the right users, roll it out widely or remove it. According to Aneesh, middle management will devote its effort to building these systems.

> So, having a system for sort of running, testing, scaling, or culling experiments more important than it's ever been before.

Source: [The New Career Map for Software Engineers, 23:45](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=1425s)

### Try everything rather than debate everything

*Aneesh Chopra · opinion*

Not every experiment will be rolled out to 100%, but more will see the light of day; you will reach a better product because you will have tried everything, not because PMs argued. Designing these systems becomes harder.

> that's cuz you tried everything not because a bunch of PMs got in a room and argue about everything.

Source: [The New Career Map for Software Engineers, 27:03](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=1623s)

### Don't lock yourself into a tool or a model when everything changes fast

*Steve Yegge · advice*

Getting attached to a specific IDE or model can become a burden when everything flips within six months. Staying resourceful and keeping up with the changes has served Sourcegraph well.

> if you choose to be inside of an IDE, you may have tied yourself to an IDE that's an anchor, a boat anchor.

Source: [Vibe Coding Is The Only Future - Steve Yegge, 47:22](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=2842s)

### Working as two or three is better than a vibe-coding one-man show

*Philip Su · opinion*

Having a coworker lets you debate an idea and handle an urgent hotfix with more than one person. He predicts that after a few months alone, you realize the value of being at least two or three.

> there's a real value in at least having two people, maybe three people, right?

Source: [Why Even The Best Engineers Are Afraid Of What’s Coming | Philip Su, 34:16](https://www.youtube.com/watch?v=BgE6yfblex0&t=2056s)

### Build with an agent in layers rather than in a single prompt

*Steve Huynh · method*

Start with a minimal base (e.g. a diagram with hard-coded data), add features gradually, then test, debug and adjust, and finally publish. Example: a Chrome extension for Sankey diagrams, with no prior experience, submitted to the Chrome Web Store in one day.

> My strategy is to build something basic and slowly work my way up to a polished product instead of trying to oneshot it.

Source: [My Team Of Agents Shipped in Hours - *INSANE* (Warp), 2:13](https://www.youtube.com/watch?v=xbvE_aoZ508&t=133s)

## Open source facing AI-generated contributions

### Traditional open source is swamped by AI-generated pull requests

*Steve Huynh · opinion*

Maintainers of big packages get an avalanche of poor-quality PRs, impossible to review by hand. Demetri adds that many reject everything wholesale, otherwise you need an AI to triage and keep only a few PRs worth reviewing.

> traditional open source is kind of dead right now.

Source: [How Engineers Become Invaluable (AI Can't Do This), 30:24](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=1824s)

### Facing the flood of PRs, use AI to triage if you don't reject everything

*Demetri Spanos · method*

The AI preselects, for example, 3 PRs out of 50 or 500, explains how they would fit in and writes a test suite to verify them.

Source: [How Engineers Become Invaluable (AI Can't Do This), 31:31](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=1891s)

### An open source model that only works if contributors enjoy it won't last if you damage that desire

*Demetri Spanos · opinion*

The idea of publishing an 80% skeleton that everyone completes with their own AI runs into the problem of motivation: open source rested on desire, not economic rationality. If people no longer see the project through, many will stop, unless a new generation likes this model.

> if you ruin the vibes and make people unhappy doing it, then they're just going to stop doing it

Source: [How Engineers Become Invaluable (AI Can't Do This), 33:43](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=2023s)

### What remains of never-ending work: an evolving threat and an evolving spec

*Demetri Spanos · example*

curl is in direct contact with the network, so exposed to new threats, and has to keep up with changes to the HTTP protocol. Projects subject to either of these two pressures require ongoing maintenance; he doubts there are that many.

> an ongoing threat environment and then an ongoing protocol or spec environment.

Source: [How Engineers Become Invaluable (AI Can't Do This), 33:12](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=1992s)

