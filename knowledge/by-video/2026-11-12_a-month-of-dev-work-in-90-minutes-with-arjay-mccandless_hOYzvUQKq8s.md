# A Month of Dev Work in 90 Minutes With Arjay McCandless

[Watch the video](https://www.youtube.com/watch?v=hOYzvUQKq8s) · 62 takeaways

## Steve stopped coding for his business and his channel, then caught up on AI with help from creators

*0:37 · Steve Huynh · anecdote · Career choices*

After nearly 20 years at Amazon, he left engineering to develop his business and his YouTube channel, a choice he considers good at the time. In October 2026, AI having become undeniable, he decided to have creator friends, younger than him, teach him the state of the art.

> when the student is ready, the teacher appears.

## Chaining architecture, deployment, tests and CI/CD entirely through the agent

*2:17 · Arjay McCandless · method · AI*

The plan for the session: create and iterate on the architecture diagrams, then have the CloudFormation written via the AWS CLI in Claude Code, deploy a complete serverless application, test it, set up the dashboards and CI/CD in GitHub.

> So we'll start by creating the architecture diagrams, iterating a little bit on exactly how we want everything to look.

## Before deploying, have an architecture diagram produced and validated

*3:22 · Arjay McCandless · method · AI*

First step with an agent like Claude Code: tell it what you are building (here a Medium clone, Conduit, on AWS) and ask it for a draft diagram in a tool like Lucidchart. You review it, then give long feedback (by voice if needed) to correct the choices, for example API Gateway, Lambda and DynamoDB rather than ALB, Fargate and Postgres. The code comes after.

> The first thing I like to do before deploying any system is trying to get a complete visualization of what the design should look like.

## The first design proposed by AI serves as a solid base for discovering the components

*4:28 · Arjay McCandless · opinion · AI*

Even if imperfect, it gives a starting point for going over AWS components that you previously had to know in advance. As an intern, Arjay did not know how to design a simple CRUD API.

> it gives you a really solid baseline for looking at all the components of an AWS system

## A diagram made of AWS icons connected by lines is not a system design

*8:54 · Steve Huynh · criterion · Technical interview*

Steve says that one of his annoyances with SDE 1s and 2s was getting, as a "system design," AWS building blocks assembled like Legos. What he expects is the design itself, not an assembly of services.

> like all these SD ones and twos coming in is like, here's my system design and it was just like a bunch of AWS icons with lines between them

## Handing the reading of a large document to a sub-agent saves context

*10:39 · Arjay McCandless · figure · AI*

Arjay praises the recent optimizations: a sub-agent reads a document to report back a single answer, instead of loading the whole document into the main context.

> using a sub agent to read a document to get one answer is actually very smart

## Give the agent the team size, maintenance capacity and expected traffic, otherwise it over-engineers

*11:13 · Arjay McCandless · advice · AI*

Without a guiding hand, the model proposes an oversized architecture (CloudFront, Elasticache, WAF, read replica, etc.). Stating in the initial prompt the size of the team, its ability to maintain and the number of weekly users expected calibrates it, especially when you do not know the stack well.

> it can do if you don't have a guiding hand over it or you don't give it a rough estimate for how big your development team is

## One to two weeks of work brought down to a few minutes

*12:19 · Steve Huynh · figure · AI*

According to Steve, setting up this serverless API took one to two weeks before AI; Arjay agrees for a basic API with endpoints and tables, and offers to do it in five minutes.

## Lots of "skills" added to agents now hold back recent models

*14:31 · Arjay McCandless · opinion · AI*

For older models, skills helped maintain code quality and reusability. Arjay thinks that today they bloat the context without bringing anything: the model knows how to write good code and asks on its own about the important decisions (for example infrastructure as code). He trusts the model and its default environment more and more.

> think a lot of skills now will hold back your models.

## Focus your review on the critical decisions made upstream rather than on every line of code

*15:35 · Arjay McCandless · method · AI*

What counts is the final product. Arjay reviews the architecture, the way of testing and deploying, otherwise you end up with three VPCs and 100 useless services. Once in the code, he reads very little of it, but stays attentive when something visibly does not work.

> I spend most of my time reviewing the most critical decisions

## The agent still misses some recent best practices: you have to keep a high-level eye

*16:43 · Arjay McCandless · example · Engineering craft*

Two cases he experienced: too many workers relative to the cores, with poor FastAPI performance (the agent later profiled it and found it), and a Java API without virtual threads, even though they are very important with modern Spring Boot. He assumes that training on old code causes practices that are two to three years old to be missed.

> there's still some stuff like that, especially with newer features of older frameworks

## Many seniors and principals no longer read the code before the PR, but still test features by hand

*19:26 · Arjay McCandless · opinion · AI*

From his conversations, especially at startups, the step of reading in the IDE is disappearing: review happens in the pull request on GitHub. On the other hand they ask for everything to be launched on localhost to test manually before production.

> they're definitely not reading the code until it's in GitHub.

## Keep the mode with permission requests on a serious project

*23:54 · Arjay McCandless · advice · AI*

Claude Code's "auto" mode classifies slightly risky actions and asks for permission, while the no-permissions mode does everything (including an rm -rf); many turn it on to let it run for 30 hours. Arjay considers them almost equally efficient, and further on recommends watching where the tool stops when the project is serious, for example for a database migration.

> you could think of it running a Jev under the hood to classify anything that's, you know, a little bit risky

## Does opening several terminals on the same project make sense?

*26:36 · Steve Huynh · question · AI*

Arjay answers that some do it with git worktrees, but that he rather agrees it does not: the mental load of many terminals is huge. Parallelization is worth it across different projects.

> it doesn't necessarily make a ton of sense to have multiple terminals open for the same project.

## Running ten agent sessions in parallel is mentally expensive

*27:09 · Arjay McCandless · advice · Productivity*

Alternating between five or six projects (video, wedding app, reel) is now possible but forces you to remember where each one stands, which drains you much faster than a single debugging problem. He avoids several terminals on the same project, and instead recommends unrelated pieces of work: as at Amazon with three independent tickets, you switch when one is blocked.

> cognitive load that you take on by having 10 different terminals open is immense.

## Have several unrelated pieces of work so you can switch when one is blocked

*28:16 · Arjay McCandless · method · Productivity*

At Amazon, he liked having three independent tickets: a code review or a product manager is blocking you, you move to another. Agents amplify this way of working; a hook makes them hand control back when a long task on a virtual machine finishes.

> it's just nice to have work that you can switch off to

## After a deployment by an agent, do a sanity check in the console and in the application

*31:01 · Arjay McCandless · method · AI*

Arjay checks in AWS (CloudFormation, API Gateway) that the resources created match what he expected, then tries the published application. You can skip it if you trust it a lot, but it is a cheap safeguard.

> it's nice just to get a sanity check of

## Migrate a database with active users in several phases, with no downtime

*36:59 · Arjay McCandless · method · Engineering craft*

The answer depends on the number of active users, but one minute of unavailability is still very serious. He would do two or three phases: both databases in parallel, verification that the data is synchronized, then cutover.

> A minute of downtime is terrible, right?

## Tech debt will weigh less, because future models will be able to clean it up

*37:34 · Arjay McCandless · opinion · AI*

Arjay thinks the debt taken on today becomes almost an investment, since better models will absorb it. It is his bet, based on the assumption that models keep progressing.

> as the models get better any tech debt you take on now is almost like tech investment

## Will technical debt still be an issue when product complains about slowness?

*37:34 · Steve Huynh · question · Engineering craft*

Steve objects that "we've accumulated debt" isn't a good answer to a product manager who asks why we aren't moving faster, and asks whether we could have AI plan and pay down that debt while we sleep. Arjay thinks so.

## A poorly designed API with 150 clients: the real cost is the migration

*38:41 · Arjay McCandless · anecdote · Engineering craft*

An incompatible V2 only delivers its gains once the old version can be removed, so once all the clients have migrated. That blocker is what kept the debt frozen, not writing the new API.

> it was a poorly designed API.

## Agents make API migrations across 150 clients feasible

*38:41 · Arjay McCandless · example · AI*

At Amazon, Arjay owned a microservice with a poorly designed API and about 150 active clients: an incompatible V2 would only be worthwhile if all of them migrated. The solution identified was to open the migration PR for each one, but nobody wanted to write 150 of them. An agent can now do it, provided you have very good CI/CD.

> if we opened a PR on every single person's repo doing the migration for them, it would probably work.

## Selling CD to VPs with hygiene as the only argument was hard

*39:46 · Steve Huynh · anecdote · Engineering craft*

Steve was driving continuous deployment across thousands of pipelines at Prime Video. The VPs asked what the investment would return compared with new features, and he had little better than "it's the hygienic thing to do and it will let us scale." He notes that agentic development is now pushing everyone toward CI/CD.

> I didn't really have a good answer other than like it's the hygienic thing to do.

## Without CI/CD, an organization is doomed in the age of agents

*40:22 · Arjay McCandless · opinion · Engineering craft*

At today's development speed, not deploying continuously stacks up features: after two days, you ship 100 changes at once in a cascade, which isn't sustainable. CI/CD is also a prerequisite for large-scale automated migrations.

> CICD is a must have. If you don't have it in your org, you're cooked.

## Endlessly generated tests and alerts are only worth something if you can manage them

*41:59 · Arjay McCandless · example · AI*

The founder of Nano Claw had an agent that tested every PR in a browser and on the command line, commented on the problems, which another agent fixed, then it started over. He turned it off because of the noise. Arjay's takeaway is that being able to generate tests and alarms without limit does not mean you should.

> infinite tests and we can have infinite alarms on everything. But do we want to?

## A database resize announcing 5 minutes of downtime after the click

*43:02 · Arjay McCandless · anecdote · AI*

On Supabase, at 80% CPU, Arjay clicked resize and only learned afterward that there would be 5 minutes of unavailability (in the end there was none). The warning should have come before; he appreciates that AIs now keep you from shooting yourself in the foot.

> you really should have said that upfront.

## A slip-up at Amazon modified 70 million rows in production

*43:36 · Steve Huynh · anecdote · Engineering craft*

In his early days, a small interface let people run arbitrary SQL against the production Oracle database, with rudimentary access control. Someone misclicked, the query was auto committed and overwrote the state of about 70 million rows; they had to own up to the business and restore from tapes.

> It auto committed everything, of course.

## Keep the old database after a migration and only delete it by hand

*45:15 · Arjay McCandless · advice · Engineering craft*

The agent kept the DynamoDB table and set it to not be deleted. Deletion is then done deliberately in the console, by typing the table name. Steve considers this a healthy practice.

> It mentioned it kept the DynamoDB table and it's set to not delete.

## Have the agent do the profiling and keep the decision

*47:27 · Arjay McCandless · advice · Engineering craft*

Many developers were hesitant to do in-depth profiling. The agent can install the observability tools, find what is consuming CPU and give the high-level results; the developer decides what to do.

> it'll just give you the high-level results and you as a developer can make the decisions around that

## At large scale, gaining 2 to 3% on performance is real money

*48:01 · Steve Huynh · opinion · Engineering craft*

For lack of time, people often preferred to increase AWS spend and scale horizontally. Yet profiling reveals gains (dependencies to remove, number of threads, log writing) that are worth a lot on large fleets. For Amazon's advertising teams, a request not processed within the latency budget is lost revenue.

> save like a marginal 2 to 3% on performance

## The log level is a tradeoff every team learns the hard way

*49:41 · Steve Huynh · anecdote · Engineering craft*

At Prime Video, application logs were very noisy; cutting them down to errors and fatals meant losing observability during incidents, keeping them cost IO, and a default log level ends up filling the disk. Steve imagines a local classifier that would keep only the messages likely to be useful.

> At some point, everybody has run into this thing where it's like you deploy with like the default log level and then your disk fills up

## Would an agent know to reuse the CDK dashboard constructs in a large codebase?

*52:27 · Arjay McCandless · question · Engineering craft*

Arjay wonders whether it would go find the in-house construct that already provides P50, P95, P99 and utilization. This ability to interpret a large company codebase remains an open question, impossible to demonstrate outside of one.

> open questions around how well it interprets a large-scale code base

## The hardest part of monitoring is having reliable alarms

*53:00 · Steve Huynh · opinion · Engineering craft*

The constant struggle: a noisy alarm, or one that should have gone off and didn't. You should be able to ask the agent to verify that an alarm really does fire when CPU goes up and that the data actually arrives among 200 metrics.

> constant struggle is like a noisy monitor

## What is his engineering knowledge worth on this project? Almost nothing so far

*54:07 · Steve Huynh · question · AI*

For a personal blog, Steve considers he contributed nothing other than having the architecture diagram simplified; the agent did the rest correctly. A "vibe coder" would have gotten some twenty over-engineered AWS services.

> I don't think I've guided it any way other than to have it step back from the

## A public site has to protect itself from automated agent traffic

*55:13 · Steve Huynh · example · Engineering craft*

A member of his community, Cloud with Raj, discovered that most of his traffic was coming from automated sources, especially agents, and had to install heavy protection up front to stay online.

> most of his traffic was coming from automated sources, like specifically agentic sources.

## Load test from a small EC2 instance with a lightweight script

*57:25 · Arjay McCandless · method · Engineering craft*

Arjay has a cheap instance created along with a small Go application that hammers the endpoint, to see the effect on the dashboard. Without specifics, the agent may choose another technology, sometimes an expensive one.

> I'll typically just have it spin up an EC2 instance and write a just lightweight go application

## Rebuild your trust with every new model, tool or agent

*59:07 · Arjay McCandless · method · AI*

Trust does not carry over: a model can change behavior (tool calls, web search). You start again from zero, gradually raise the difficulty of the tasks, then automate more. Same approach for any new tool: ask yourself whether it can destroy a newsletter or send spam to 20,000 people, just as you do not arm a beginner at the shooting range.

> trust is not something that I carry over between models.

## Cost of a load test quantified in advance by the agent

*1:01:53 · Arjay McCandless · figure · AI*

T4g Nano instance at about 0.004 dollars per hour, to be destroyed after use; the traffic costs more than the machine, but 10 minutes at 20 requests per second only amounts to a few cents. The agent also gives the estimate of serverless costs.

## Practice predicting the model's next action

*1:02:58 · Arjay McCandless · method · AI*

The better you anticipate what the model will do with an instruction, the better you use it. This lets you know when to be specific ("look up the best practices in the AWS documentation") and when to simply say "do it" because you know it has the knowledge or will go find it.

> the more you understand what it's going to do if you say this, the more effectively you can use it.

## Idea of a "Vibe Code Olympics"

*1:04:07 · Steve Huynh · opinion · Entrepreneurship and content creation*

Bring together the best AI-savvy developers for timed events (build a site, create the most fun game in 3 hours). Arjay suggests a jury that doesn't know who made what.

> I've been having this idea about like the Vibe Code Olympics.

## When the agent fails, you have two problems instead of one

*1:05:13 · Steve Huynh · opinion · AI*

The task is left undone, and you also have to understand why the model did not do what it was supposed to, which makes trust drop. Arjay answers that you then have to work on the context: what was it missing?

> when it doesn't work, you actually have two problems.

## Give the agent everything it needs to finish its task

*1:06:20 · Arjay McCandless · method · AI*

Arjay deliberately gives read-only access to the database, to production logs, to sandboxes, to GitHub, to a simulator and to a physical device for apps. If a task fails, ask yourself what context was missing and fix it for next time.

> I'm quite deliberate with making sure that it has access to like 100% of what it could possibly need to complete a task.

## Agents have a poor feel for a product's polish and clunkiness

*1:06:53 · Arjay McCandless · opinion · AI*

What remains weak: perceiving that an interaction is clunky or lacks polish. Example: his app had no haptic feedback on the buttons until he asked for it.

> I don't think it does a great feel for if something is clunky or not

## First failure of the session: an instance not eligible for the free tier

*1:08:34 · Arjay McCandless · example · AI*

The agent chose T4g Nano, not eligible for the free tier, then switched to Micro after the deployment failed. Steve judges that it was the right choice given the context provided ("the cheapest"), with no mention of the free tier, just as he would accept it from an SDE 1.

> it could have known that that wasn't free tier eligible.

## Write reasoning principles in CLAUDE.md, while keeping it lean

*1:09:39 · Arjay McCandless · method · AI*

Arjay keeps it as short as possible. He puts in it high-level guidance on how to tackle problems, a kind of constitution, rather than "always do" rules. Watch out for the effects: "always favor high availability over cost" produces oversized designs.

> it's like an interesting way to think about the types of instructions you actually put in there can be quite

## On a team, stack a personal CLAUDE.md and a repository CLAUDE.md

*1:10:48 · Arjay McCandless · method · AI*

The files are inherited. The project one contains instructions specific to the repository: which unit tests to update when you change a given place, where the utility functions and constants live. The agent can infer it from the code, but writing it down costs nothing.

> You could have your parent cloud MD

## Choosing your language out of habit is no longer necessarily the right choice

*1:13:04 · Arjay McCandless · opinion · AI*

Arjay picks Java, Python or TypeScript because they are his languages, whereas, since he reads the code less, Rust might be better. Models lean toward TypeScript because of human preferences and might one day aim only for performance.

> now I'm not reading that much of the code. Maybe I should have written it in Rust

## Why does AI never choose Java?

*1:13:39 · Steve Huynh · question · AI*

Steve wonders whether it is because little enterprise Java is public on GitHub, and therefore whether the model chooses the right tool or only what it knows. Of his 18 years at Amazon, 17 were in Java. Arjay thinks that if it were trained on enterprise code it would choose Java every time, and that people will increasingly follow the model's default stack.

> Is it because that people typically don't check a bunch of Java in into GitHub and that most Java is like behind the doors of you know like corporate?

## A badly written loop against SQS got him a call from the developer in the middle of the night

*1:15:17 · Steve Huynh · anecdote · Engineering craft*

While testing AWS services in beta to build a prototype of CloudWatch, he was checking the queue size in the inner loop. The SQS lead called him because of the traffic and had him move that check out of the loop, then went back to sleep.

> I got a call from the the lead SQS developer

## Arjay lives off content and two products after big tech

*1:17:27 · Arjay McCandless · anecdote · Entrepreneurship and content creation*

He publishes on YouTube, Instagram and TikTok (system design, load testing) and, with his wife, runs full time a Duolingo-style app for system design and an AI-based wedding planning app with a few thousand users.

## Expose yourself to paradigms missing from your daily work for system design

*1:18:00 · Arjay McCandless · advice · Technical interview*

At Amazon, everything he did was CRUD with API Gateway, Lambda and DynamoDB, without ever touching Kafka and rarely SQS. He also recommends LeetCode and Hello Interview to go in depth.

> Never exposed to things like Kafka.

## Building an AI product for newcomers teaches what you don't learn elsewhere

*1:18:32 · Arjay McCandless · example · AI*

His wedding app had him work on the harness, evals and prompt caching. His customers have never used ChatGPT: one, invited by the agent to attach her guest list, sent it by email to Arjay.

> I've gotten to experience a lot of AI engineering and like building out a custom harness and writing evals

## Have one or two side projects to push AI all the way, then bring back to work what is reasonable

*1:19:05 · Arjay McCandless · advice · Learning*

A project where you can let loose completely (free app, dream game) serves to find the limit of what AI can do; you then come back down to a cautious level at work. This lets you stay on the cutting edge and ahead of others.

> It's cool to be building this stuff where you can really push the envelope on what's possible

## Even with a job at a big tech company, build from scratch with outside tools

*1:20:10 · Arjay McCandless · advice · Learning*

For an SDE II at Amazon, Google or Meta: a side project exposes you to tools and models other than those imposed internally (Kiro, Muse) and lets you work without the ecosystem's guardrails. Many engineers have never gone zero to one: they maintain, migrate or add an endpoint, whereas you can now stand up a complete web service in an afternoon.

> I'm surprised by how many big tech engineers I meet have never gone zero to one on

## Develop your product sense: knowing what to build matters more and more

*1:21:47 · Arjay McCandless · advice · Career choices*

Knowing the stack remains useful, but knowing what to build or not is becoming decisive. The product, design and engineering roles are converging without one eliminating another, and understanding several sides can only help.

> knowing what to build and what not to build is increasingly becoming more and more important.

## A project with real users teaches business context, useful for moving up

*1:22:53 · Arjay McCandless · opinion · Entrepreneurship and content creation*

The main benefit of side projects remains educational, especially since many engineers will never dare to announce them. But receiving customer requests and deciding whether to act on them makes you understand the business, which is important as you progress as an engineer.

> understanding business context is important as you move up as a software engineer.

## Developer jobs are not over but are changing (Jevons paradox)

*1:23:27 · Arjay McCandless · opinion · AI*

Cheaper software creates more demand. Example: a fishing app for 50 million American anglers can be doubled with a version for Gen Z (5 million) or for older people, profitable because a single person can make them instead of five. He expects many small companies with different audiences rather than one mega-company of 100,000 developers.

> No, but they're not going to be the same as they have been historically.

## Writing the software is only a small part of the battle

*1:26:45 · Arjay McCandless · opinion · Entrepreneurship and content creation*

The number of apps submitted has exploded while the number making money is slightly down: a lot of bad software. A solo builder also has to tell the story of the product and convince people it's worth their time; engineers who strike out on their own often don't know this.

> making software is only one small part of the battle and it always has been

## Incumbent software vendors cannot change abruptly and risk getting crushed

*1:28:25 · Arjay McCandless · opinion · Company culture*

Long-standing trust and data are moats, but Apple cannot overhaul Siri for its whole user base, nor can Adobe replace the Photoshop shortcuts with a chat. They will have to embrace the technology or be overtaken by AI-native competitors.

> either these companies have to embrace the fact that the new technology is here and we have to change, or they're going to get crushed

## Feats of massive generation remain experimental

*1:30:04 · Arjay McCandless · opinion · AI*

Thousands of PRs a month or a TypeScript to Rust rewrite show the possible limits and have value, but the average developer will not work that way. Production code, stable and highly available, remains another territory.

> there's always going to be people doing crazy stuff because you can and they should.

## Distributed systems remain hard: GitHub's outages come from multiplied load

*1:30:37 · Arjay McCandless · opinion · Engineering craft*

Availability isn't solved the way code is, hence the high pay of the rare distributed systems engineers. The volumes of repositories, commits and pushes have exploded: at Amazon, one commit a day put him in the top 5% of his organization, and today he makes 30 to 40 a day. GitHub wasn't designed for that, and he doesn't believe its developers are shipping slop.

> availability is and distributed systems on the whole are still a very complex beast.

## Code seems solved; the labs should tackle availability and observability

*1:32:16 · Steve Huynh · opinion · AI*

Steve wishes they would put as much effort into observability, availability and resilience as into code generation. Attention has shifted to QA, even though people hate it.

> I would love the labs to put a focus on observability, availability, resilience as much as they did on code generation.

