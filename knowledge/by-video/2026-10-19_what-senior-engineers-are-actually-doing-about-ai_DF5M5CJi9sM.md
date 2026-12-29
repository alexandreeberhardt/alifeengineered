# What Senior Engineers Are Actually Doing About AI

[Watch the video](https://www.youtube.com/watch?v=DF5M5CJi9sM) · 58 takeaways

## Young engineers worry about AI far more than their elders ever did

*1:06 · Demetri Spanos · anecdote · AI*

Demetri runs an informal mentoring network of engineers in their early twenties, who talk to him a lot about their fears about AI for their careers. These are worries that he and Steve never had at the same age.

> I hear from them a lot about uh concerns that that they have about AI in their careers that certainly uh you and I never had.

## AI shakes up juniors and experienced people, but with different problems

*2:14 · Demetri Spanos · opinion · AI*

Demetri Spanos, who has decades in AI and ML, describes a gradual spread: reserved for a few specialists at Google or Facebook 20 years ago, then for ML teams of 4 or 5 people around 2015, it now touches almost every job in tech. Juniors and mid- or late-career people are both disrupted, especially on code, but face very different incentives and problems. So they need to be advised separately.

> Those two groups face very different incentives and very different problems that they have to solve.

## Even skeptics admit that AI will write a large share of code within a few years

*2:47 · Demetri Spanos · opinion · AI*

According to him, even most skeptics judge that AI is progressing fast enough to account for a significant share of at least low-stakes code within 3 or 4 years. For the enthusiasts, we are already there: apart from the hardest problems, frontier models are enough with tests. People who six months ago said they never wanted to use it now consider it inevitable, hence the anxiety of new grads about the value of their skills in 5 years.

> from the boosters case, we're basically already there.

## Keep the ability to write quality code by hand, while using AI

*5:31 · Demetri Spanos · example · Learning*

He follows about seven engineers in their early twenties who care about knowing how to write good code by hand, which he presents as a personal preference and not an obligation. At work, though, they already do about 70 to 80% with AI and 20 to 30% human review and touch-ups, an AI share that will probably only go up. Ten years ago he could confidently say to invest in Go or Rust; today, the only certainty is that you can't ignore AI.

> it seems clear that you can't can't ignore it.

## Ignoring the fundamentals may work for 2 or 3 years, but will cost you later

*8:14 · Demetri Spanos · advice · Learning*

A junior could probably neglect data structures, algorithms and hardware in the short term, because the models are good and employers want people who are comfortable with agents. The risk is not knowing how to evaluate the AI's answers in three years, when the tasks go beyond the junior level. A junior task is well bounded (a feature, some bugs) with clear success, whereas a senior's choices have long-lasting consequences that are hard to measure.

> eventually you are not going to know how to evaluate the answers that an AI gives you

## The senior stands out through decisions whose consequences are long-lasting and hard to measure

*8:47 · Demetri Spanos · criterion · Promotion and levels*

Junior work is narrow: a feature or a group of bugs, with clear success and failure, and once it's delivered you don't think about it anymore. As you move up, the systems you build and especially those you choose to integrate or adopt have long-term effects that are harder to evaluate.

> the systems that you choose to to integrate or adopt, those systems have long-term consequences that are harder harder to measure.

## Understand at least one level below the one you work at

*9:54 · Demetri Spanos · method · Engineering craft*

Intuition about a system's behavior comes from an understanding located at least one level below the one you work at. In Python, that means knowing the behavior of the interpreter, the built-in data structures, the memory consumption of a dict versus a list. This intuition is mostly useful where the effect of a choice (rewriting in Go or Rust) is impossible to measure strictly.

> that's coming from you having an understanding that's at least one level below wherever you're working.

## LLMs are also progressing in informal engineering reasoning, with no metric to prove it

*10:28 · Demetri Spanos · opinion · AI*

People mostly talk about progress in code and closed tickets, which are quantifiable. Demetri judges subjectively that broad reasoning is also improving markedly, even if he cannot put a number on it. This is what will decide how long we can do without the fundamentals.

> We don't have good metrics for the the broader reasoning powers yet, but just my own subjective opinion is that they're getting substantially better there as well.

## Whether or not to read AI code depends on personality and type of work

*12:07 · Demetri Spanos · opinion · Engineering craft*

He reads the code: in mathematical computation and in AI internals, a wrong minus sign or an integer instead of a float do not show up in the outputs. Among his clients, some generate 10,000 lines and read everything, a bit more slowly but much faster than by writing, while some very good friends settle for testing. In his view, it is more a matter of personality and nature of the work than of management policy.

> it really really matters if you get like a minus sign wrong or if you're multiplying by one as an integer

## Keep a mental model of the project with its control "knobs"

*14:20 · Demetri Spanos · method · Engineering craft*

The bad case: AI generated 100,000 lines and you do not know the subsystems, the database schema or whether microservices exist. The good case: you can say which components the latency comes from, how to act on it, and in which module to factor things to differentiate two styles. As the person responsible, ask yourself what levers you have to improve, control and adapt the system; this ties in with Mitchell Hashimoto's whiteboard test, cited by Steve.

> what's your mental model of the project and what are the control surfaces

## The proof that you understand a system: knowing how to aim your changes

*14:52 · Demetri Spanos · criterion · Engineering craft*

If you put a system on a whiteboard, it is to explain it to someone who wants to change it. The key is an understanding detailed enough to direct the modifications, rather than begging the LLM. He thinks that knowing where the internal decisions were made will remain valuable.

> having some kind of sufficiently detailed understanding of what's happening so that you can aim your changes in a reasonable way.

## With AI, the distinction between line managers and senior engineers is fading

*15:58 · Steve Huynh · opinion · Leadership*

Steve sees a compression between first- and second-line managers and senior or staff engineers. He reports the words of Kun Chen, an L8 engineer: directors don't know what the code looks like, couldn't draw the systems, give orders and only look at results.

> Directors don't know what the code looks like. Directors can't really go in and whiteboard how the systems are going to go.

## Make sure the director prefers going through you rather than through AI

*17:37 · Demetri Spanos · advice · AI*

A director could ask AI directly to improve P95 latency; your value is having the expertise to do it better than them, so that they keep giving you the work. He warns that this can be done pathologically, like the engineer whose obscure system guarantees their job: do not do that, do it in a virtuous way. He reasons on a horizon of about 5 years for the juniors he mentors.

> whatever it is you do with AI, make sure that someone at the director level still prefers to route that through you

## Keep your edge over the LLM by knowing the internal architecture

*18:43 · Demetri Spanos · method · AI*

When the director asks you, be able to answer that you have read the code, that you understand the architecture and that you will know how to direct the LLM to this and that place, which they would not know how to do. This advantage holds for now: the informal engineering judgment of AIs is improving and it is hard to quantify.

> I can direct the LLM to work here and here and here and the director wouldn't know to do that.

## A senior wants trusted people to delegate a business goal to

*19:14 · Demetri Spanos · criterion · Leadership*

The value of a more junior engineer: the manager says the P95 needs to improve because the competition does better, and expects five concrete options with their trade-offs in order to judge the business impact (cloud bill, for example). Remain the person people want to delegate to, so that nobody wonders why not delegate to AI.

> Give me the five things that you think we can do, and then I can evaluate the business trade-offs.

## We are moving from prescriptive to declarative steering of LLMs

*20:17 · Steve Huynh · opinion · AI*

Steve insists on always knowing which levers get you the results you want, which is hard without understanding the internals. He sees a tension: LLM use is sliding from "here is how to do it" to "here is what I want, no matter how".

> You should always have a really good sense of that.

## The planning horizon of a career has fallen from 10 years to 2 or 3

*21:22 · Demetri Spanos · opinion · Career choices*

Demetri says that ten years ago he could project a mentee's career over ten years; today only over two or three. He finds it hard to guarantee that a piece of advice won't cause someone to miss an important opportunity in the long run.

> my ability to model people's careers, maybe it extends out two or three years.

## Modest projects almost generate themselves, not those close to the state of the art

*21:55 · Demetri Spanos · opinion · AI*

For projects of a few tens of thousands of lines, with moderate goals and expected quality, he judges that you can now pay and get a decent result. Close to the state of the art (ray tracing, attention mechanisms, option pricing), knowing what to do remains the hard part and the results are uncertain. His highest client budgets (50,000 to 100,000 dollars) change nothing: experts with 15 years of experience produce a much better architecture, while still benefiting from the speedup of LLMs.

> It is still iffy anywhere that you're trying to do something close to the state of the art.

## A third of the experienced engineers around him are worried and hanging on

*24:41 · Demetri Spanos · figure · Career choices*

Out of about twenty peers with comparable experience (in their forties), whom he knows well, about a third are at Google, Amazon or Meta, well paid, worried and waiting without knowing what the job will become in 10 years. He points out that at 45, you need to have a story for your life at 55 or 65. He warns that this sample is small.

> you still need to have a story about what's going to happen in your life when you're 55 or 65

## "Solo unicorn" strategy: an expert surrounded by AI who builds a product

*25:45 · Demetri Spanos · example · Entrepreneurship and content creation*

A second third of his peers is trying to build a product alone, replacing about fifty good engineers with AIs. The engineer provides at the top the domain expertise, engineering management, project breakdown and sense of market value, to sell the product or get it acquired. These attempts only started in the second quarter and the results are not yet known.

> maybe I can just provide all that at the top and try to build a product that I sell myself or maybe gets acquired

## A big tech job may not last 10 years, even with long experience

*26:17 · Demetri Spanos · opinion · Career choices*

Leadership could decide it no longer needs as many developers of a given language, even with 25 years of experience: some, not all. It is this worry that pushes some of his peers to prepare an exit.

> We might need some of these people, we definitely don't need all of these people.

## Alternative: an AI-powered solo dev shop

*27:23 · Demetri Spanos · example · Entrepreneurship and content creation*

The last third, with no product idea, plans to leave big tech to build apps or marketing presences for small businesses by driving AI agents. He knows agencies that only do restaurant websites and do very well. He sees no obviously better strategy than these three paths: hang on, solo unicorn or solo shop.

> what I can do is I can use my expertise uh and my ability to drive a network of AIs, and I can go and work with small businesses

## If code gets created 10 to 100 times faster, where is the new software?

*29:01 · Steve Huynh · question · AI*

Steve asks why he uses the same apps as five years ago, with no explosion in quality or features. He even notes degraded availability, citing GitHub. The question tests the gap between the promises of AI and what a user observes.

> I'm still using the same apps that I was using 5 years ago.

## Two skeptical tests for judging the promises of AI

*30:05 · Demetri Spanos · criterion · AI*

First test: is there an application that is excellent on its own that could not have existed without AI? Second test: a very good application built for 10% of the cost, time or risk? He says he has seen neither and asks to be shown counterexamples.

> It's amazing just standing on its own. We don't care how we got it.

## A team's real productivity gain with AI: about 20%

*31:10 · Demetri Spanos · figure · AI*

He measures the economic value produced by a team in 6 months with AI compared with what it would have produced without, not the number of PRs generated. For mature teams, he estimates the gain at around 20%, not 10 times. Limit: he sees three to five companies a year, far from a large sample.

> that economic value estimate uh improvement is in the ballpark of 20%.

## An elk calling practice app, built by a non-developer with AI

*32:17 · Steve Huynh · example · Entrepreneurship and content creation*

A friend of Steve's, comfortable with technology but not a developer, vibe coded a mobile web app that analyzes your imitation of the call for elk hunting, and is preparing an iOS version. Steve draws a counterargument from it: from the outside, you wouldn't know it had been entirely generated.

> he was able to vibe code this app.

## AI-generated apps could remain invisible, like GeoCities or Wix sites

*34:25 · Demetri Spanos · opinion · AI*

One hypothesis explains why we do not see an explosion of applications: tools let people make small software for a personal need or a small business, like GeoCities and then Squarespace or Wix. Millions may exist without anyone hearing about them. He presents it as a hypothesis to check over one or two years.

> It lets you bring your your personal small context and put it into a technological artifact.

## Counterargument: simple tools support real successes, but vibe code does not yet reach the top tier

*37:08 · Steve Huynh · opinion · AI*

Search and recommendation engines only surface the best, and vibe coding has trouble reaching that level, which would partly explain its invisibility. Steve objects however that many businesses succeed with simple WordPress sites, the fastest path to a site.

> And the business can be definitely successful by using in some of these things.

## Meta reportedly tried to rehire managers after massive cuts

*37:41 · Steve Huynh · anecdote · Company culture*

Steve relays reports that some Meta groups were cut by 75 to 80% despite record profits, then the company reportedly tried to take back managers who knew all the secrets of the systems and to bring people who had become ICs back to management. This is hearsay that he presents as such.

> trying to hire back a bunch of managers that knew where all

## The current layoffs may come down to leaders' gamble and euphoria, not just AI

*40:28 · Demetri Spanos · opinion · Career choices*

Some leaders believe in a radical change, reinforced by Twitter/X surviving about 80% layoffs, and wonder if they could do the same. He also sees about a 50% resemblance to 2007-2008, when rising curves encouraged risky bets before massive layoffs. He specifies that this is speculation, without economic expertise.

> it feels like maybe 50% in that direction, that things are blowing up

## Steve thought Twitter would collapse after the layoffs, and was wrong

*42:06 · Steve Huynh · anecdote · Company culture*

He judged that Musk did not understand the technology (notably GraphQL) and that firing almost everyone would bring the service down. That did not happen, and he considers that X is perhaps more relevant than ever. He frankly admits his mistake.

> I was totally one of those people that thought that Twitter was going to keel over and die. It did not.

## Layoffs also serve to push up the stock price and remove low performers

*43:45 · Steve Huynh · opinion · Company culture*

Steve suspects a financial maneuver: the stock goes up when you lay people off. The occasion also serves as cover to get rid of employees who are low performers or difficult to fire by other means. For Meta, with record profits, he considers the cut self-inflicted.

> using it as cover to get rid of low performers that are difficult to to fire

## Companies keep those who truly adopt AI

*44:51 · Steve Huynh · criterion · AI*

Strong contributors who master AI and agents are more rewarded than ever, whereas six months earlier people imagined replacing teams with PMs with a Claude Code subscription. From what he sees, those who apply AI to their work are retained, those who do not contribute clearly and do not take it up are more at risk of leaving.

> people that are really leaning into AI and applying it to their current workforce, those are the people that are being retained.

## High-performing experts resign rather than work "AI first"

*45:56 · Demetri Spanos · anecdote · Career choices*

Being well regarded now comes through performance with AI. Yet he knows specialists, excellent before AI, who believe they can't do their job with the required rigor in the way being imposed and have announced their departure. He illustrates with a hypothetical case in computer security so as not to identify the people.

> I can't do uh my job at the level of diligence that the job demands of me using AI in the way you want me to use AI.

## Part of "AI" usage is staged to satisfy a metric

*47:01 · Demetri Spanos · anecdote · Manager and office politics*

Engineers who are required to close at least 20% of their tickets with AI simply declare 20% as done by AI. Some of the AI-related rewards are therefore misdirected: it's an ordinary corporate dynamic.

> I have to be using AI to close at least 20% of my tickets, so I just pick 20% and call it AI

## Judge yourself on results: use AI to ship more and faster

*48:38 · Steve Huynh · advice · Visibility*

Lines of code and tokens burned are bad measures because they're inputs, easy to inflate. What counts is what was produced. As insurance, he advises using AI to ship more, faster.

> I think a a good way to have an insurance policy is to use AI to to ship more things at higher speed.

## Would you rather have four engineers without AI, or three plus the fourth one's salary in AI credits?

*50:51 · Demetri Spanos · question · AI*

He asks his clients this question to frame AI adoption, with junior engineers of big tech level. It forces a comparison of cost and value, and plays out differently depending on size (9 versus 10 engineers). According to him, around three or four, people often prefer four engineers with AI to five without, for a comparable bill, which matches his gain of about 20%.

> would you rather have those four people without AI, or would you rather have those three of them, and then the salary of the fourth in frontier model AI credits?

## Will the "data center of geniuses" cost as much as the geniuses?

*52:33 · Steve Huynh · question · AI*

AI can work at any hour, versus about 8 hours a day for a human, but the labs publish their revenue and not their margins. Steve suspects that between data centers, compute, pre-training and inference, the real cost of replacing a developer could approach their salary.

> I think the big thing is like is that data center of geniuses going to cost like 100 geniuses?

## The economics of replacement by AI vary by country

*53:41 · Demetri Spanos · opinion · AI*

Comparing AI with the salary of a 24-year-old at Google in San Francisco says nothing about Japan, Shanghai, Mumbai or Riyadh. Local labor markets can yield very different calculations.

> The economics of AI uh may end up looking very different in different parts of the

## "Judgment interrupts" limit agents that run 24 hours a day

*54:47 · Demetri Spanos · opinion · AI*

Useful work regularly stops until an arbiter says whether the result is really good, not just good on paper. AI can do everything that was asked, for example change the styles to red, and you then discover that the request was bad. We still do not know how far an LLM judge can replace this human judgment.

> how frequently are there uh what I call judgment interrupts where the process has to stop

## When outsourcing, give the remote team an end-to-end scope

*58:36 · Steve Huynh · advice · Leadership*

At Amazon, he saw the same cycle three or four times: outsource to cut costs, drift on what needs to be built, broken communication, missed deadlines, on-site visits, then bringing it back home. The split "we have the ideas, you implement" doesn't work; the remote team needs to own a topic from top to bottom.

> The best way to do outsourcing is to actually have the team own something from top to bottom.

## Unblocking agents a few hours earlier may not change much

*59:41 · Demetri Spanos · opinion · Productivity*

Decision makers spread across all time zones would make it possible to decide at any hour. Demetri doubts that gaining 4 hours on a decision matters much when generating the artifact is already so fast, even if some think otherwise.

> I do wonder if it makes much of a difference getting that decision 4 hours earlier than you would otherwise.

## Running agents nonstop doesn't get more things that matter shipped

*1:01:17 · Demetri Spanos · opinion · Productivity*

Many engineers feel anxiety as soon as their AI subscriptions are idle, and some get up at 3 a.m. to unblock their agents. He compares this to the mindset of the game Factorio: maximizing the production line. In his subjective opinion, these people visibly don't ship anything better than others.

> I don't see those people obviously shipping more stuff than matters than people who don't do that.

## Will AI make possible a complex system with no tech debt at all?

*1:02:56 · Steve Huynh · question · Engineering craft*

Steve cites Steve Yegge, who has been working on a game for 20 years and now sees, thanks to agents, how to empty a backlog that he used to triage according to what he would do before dying. He asks Demetri whether zero defects and zero debt becomes possible; Demetri answers that he is skeptical.

> is there a world, and I'd love to get your take on this, where with AI we can have a concept of a a piece of code, a defect-free system

## If a task has never been done, that is itself information about its value

*1:04:01 · Demetri Spanos · opinion · Productivity*

Clearing with AI a backlog of thousands of Jira tickets: they're there because there was always something more important. Ambitious people underestimate this signal; AI changes the cost calculation, but the question becomes what business value you get from these tickets. The main gain may be the peace of mind of a clean database.

> we underestimate the informative the information carried by the fact that you haven't done it yet.

## Amazon plans every year (OP1/OP2) and draws a line under the fundable projects

*1:06:12 · Steve Huynh · anecdote · Company culture*

They propose all the possible projects for the following year and put numbers on them; headcount often only allows doing about 10 of the 35 identified. A lot of time is spent on the boundary, where everyone argues for their project. Hiring developers who pass the bar is expensive and slow, hence the limit.

> we propose all of these different projects that we could do for the upcoming year.

## Use AI to prototype the projects just below the line

*1:08:55 · Demetri Spanos · method · Engineering craft*

After committing to the 10 priorities, prototype projects 11, 12 and 13 to see whether it changes the decision. AI moves each stage up a notch: a coffee chat becomes a clickable draft, the draft a prototype, the prototype a pillar with side features. This pushes back how far down the list you capture value with the same people.

> we're going to build prototypes of 11, 12, and 13 just to see whether that changes our minds

## Planning beyond 6 months makes little sense

*1:10:38 · Steve Huynh · opinion · Productivity*

The annual list of projects is idealized: you scope in ambiguity, then projects 1, 3 and 5 blow up in scope and 7, 8, 9 never get done, which makes the haggling pointless. With the current speed of AI, the world of six months ago is already different.

> if you're doing planning past 6 months, like what are you doing anyways?

## Do not bet the team's future on an AI workflow presumed stable

*1:11:44 · Demetri Spanos · advice · AI*

Orchestrators moved in six months to versions with loops and then swarms, and another break is likely in six months. Invest resources in the short term to explore these tools, but do not believe you have found the definitive method.

> I would not bet my team's future on that even though I would invest my team's resources in the short term to explore that.

## Startups that pivoted to a trendy tool saw their base evaporate

*1:12:52 · Steve Huynh · anecdote · Entrepreneurship and content creation*

Steve cites founders who went through YC who, six months earlier, had pivoted to installing OpenClaw for customers; that niche has largely died out. He draws from it the question of how to build a business on such shifting sands.

> how can you build a business on such shifting sands?

## Aim for a niche the models won't absorb, where brand and distribution matter

*1:14:34 · Demetri Spanos · advice · Entrepreneurship and content creation*

A generic AI tool risks being built in by the frontier labs within a few months. People he knows are targeting niches, such as booking exotic 50,000-dollar trips that are very complex to coordinate, until now too small to justify an app. The app is easy; the hard part is brand, access, marketing and distribution.

> And then it's just uh brand and access and marketing and distribution, right?

## Treat the LLM as a "text calculator" with narrow questions

*1:16:50 · Demetri Spanos · method · AI*

Rather than giving all the data to AI, ask it very precise questions about each record: what is the name, is a refund being requested, are we within warranty, is there a callback number. Require a JSON with a confidence score or "undetermined", then cross-check with a policy document and handle the rest in deterministic code. Useful in traditional sectors (mining, lumber, textiles), where this idea is still little known.

> have the LLM just ask it a one very narrow question.

## Isolate AI in the pipeline and keep the rest in deterministic code

*1:17:54 · Demetri Spanos · method · Engineering craft*

Chain small isolated LLM computations, then process them with ordinary code (an approach Jev pushes further with structured data). This way you locate where quirks can occur and where quality control is needed; the rest is classic software engineering.

> you have isolated injection of AI into your pipeline and then deterministic ordinary code processing thing the rest of the way.

## Don't burn a big model on a task that simple computation or a classifier does

*1:19:00 · Steve Huynh · opinion · Engineering craft*

Every prompt consumes a non-negligible amount of electricity, perhaps from a polluting source: asking an LLM 2 + 2 is the wrong way. Steve likes the idea of a classifier with predetermined decisions that returns a distribution and does not blow up the scope.

> The terrible way to do it is to load it up into these transformers

## New models expand the scope: you ask for a sandwich, they redo the kitchen

*1:19:33 · Steve Huynh · example · AI*

Steve reports a friend's phrase about models that do far too much. He also cites customer service bots that people hijack to write code and take advantage of free tokens; bounded primitives would prevent that.

> these new models, when you go and ask it to do the equivalent of make you a sandwich, it like blows up scope so much that it starts to remodel your kitchen.

## Plugging an LLM with no structure into customers is a mistake

*1:20:06 · Demetri Spanos · opinion · Engineering craft*

Handling free-form customer messages with a general-purpose LLM invites problems, even if it is very easy to plug in. Steve and he cite the necessary guardrails, prompt injection, security flaws, customers who get the customer service bot to write code and a bad user experience.

> A fool's errand is using like unstructured LLM's to handle unstructured human input in a like in a business chat

## A question to ask about an AI product: what is its moat?

*1:21:47 · Steve Huynh · opinion · Entrepreneurship and content creation*

Steve is very optimistic about Jev but thinks the frontier labs will quickly buy it or develop the equivalent. He also wonders whether such a low price is sustainable for the company.

> I wonder what sort of moat did they have around this type of work.

## Stay up to date by following researchers directly

*1:23:26 · Demetri Spanos · method · Learning*

For the latest days, he goes through X and partly Bluesky, and follows researchers like Andrej Karpathy and Jeremy Howard. Starting from them and following the recommendations, you come across a whole cluster whose discussions you watch day to day. He adds voices from the profession on the business side, including Steve.

> just following a cluster of people and seeing what they're talking about on a on a day-to-day basis.

