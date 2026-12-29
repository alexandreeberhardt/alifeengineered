# I Coached an AWS Engineer From Mid-Level to Senior (Live)

[Watch the video](https://www.youtube.com/watch?v=v3Pn71WQmOI) · 36 takeaways

## A good resume is not enough: you must tell it sounding senior

*0:00 · Steve Huynh · criterion · Behavioral interview*

Many mid-level engineers get stuck at senior interviews despite a fine track record, for not knowing how to tell their stories at that level. Steve speaks as a former principal at Amazon and bar raiser, with nearly a thousand interviews conducted.

> he doesn't know how to tell those stories in a way that makes him sound senior.

## Rehearse your introduction until you no longer think about the words

*1:10 · Steve Huynh · method · Behavioral interview*

An introduction is an art: say it so many times that you no longer think about each word. This lets you focus on the message rather than the wording.

> I think giving a introduction is an art. What you want to do is you want to give the intro like so many times

## Bad introduction: the chronology of the teams instead of the person

*3:25 · Steve Huynh · example · Behavioral interview*

Aaron went through the teams (Alexa then Bedrock), what they did and their organizations. Steve answers that he wants to know Aaron, that there is too much context about organization and projects. An intro must talk about the candidate, not give the history of their teams.

> Super interesting, but it was more like a timeline of the teams

## The employer doesn't hire the team: state your own contribution

*3:57 · Steve Huynh · criterion · Behavioral interview*

Too much "we did" blurs what the candidate achieved themselves. You must be clear about your contribution and results. "We" remains acceptable for a very big initiative, provided you identify the subproblem you carried.

> unfortunately, your you know, your prospective employer is not hiring the team.

## The introduction must send a signal of fit with the company

*5:04 · Steve Huynh · advice · Behavioral interview*

Each element of the intro must help the recruiter judge whether you fit the target company. E.g. rewording for Aaron: "I've been at Amazon for 6 years, on the engineering side of language science and understanding, at Alexa and AWS Bedrock", which signals that he is an engineer and not a scientist.

> Think about the introduction as like an opportunity to give a signal about like whether you're a good fit for the company that you're applying to.

## Extract a single hard problem, simple to state, to spark interest

*6:11 · Steve Huynh · method · Behavioral interview*

In a complex project, isolate a subproblem that can be phrased simply, so that the interviewer thinks "I wouldn't know how to solve it". E.g.: Alexa without a wake word without triggering during a movie.

> If there's like a sub problem in there that is simple to state, you know, would get the interviewer to be like, man, that I don't know how I would solve that problem.

## State the problem without giving the solution in the intro

*7:18 · Steve Huynh · method · Behavioral interview*

Say "I solved this problem" without explaining how: if the interviewer doesn't see the solution immediately, they judge the candidate clever. Giving the solution right away (a rules engine with conditions) removes the magic, because solutions are often mundane.

> If you give the problem, but say, "Hey, I solved this problem." instead of saying how you solve the problem, and I can't immediately come up with the solution,

## A well-defined problem is 90% of the solution

*8:23 · Steve Huynh · advice · Behavioral interview*

Phrasing the problem in few words does most of the work: once the framing is given, the solution seems obvious ("everyone has built a rules engine").

> Cuz ultimately, a problem well defined is 90% solved.

## Cut details that are true but useless

*11:40 · Steve Huynh · criterion · Behavioral interview*

Mentioning for example the internal/external service distinction makes the interviewer prepare to have to remember it and wastes attention. If no story depends on that detail, don't say it: aim for a high signal-to-noise ratio.

> We don't need to bother the interviewer with these details.

## Good framing of the Bedrock problem: text only versus multimodal

*13:19 · Steve Huynh · example · Behavioral interview*

Instead of citing S3 and sizes: "The LLM evaluation framework only handled text, easy because it's small, with shortcuts to go faster. The scientists wanted multimodal evaluations, but videos are gigantic and those shortcuts no longer work." This shows a hard problem without drowning the listener.

> The problem I solved was that when I got there within Bedrock, the evaluation framework, which is super important for all of these LLMs, it really only handled text.

## The interviewer compares the size of your problems to their own

*14:27 · Steve Huynh · criterion · Behavioral interview*

They do pattern matching: are your problems junior, mid-level or senior level, and do they match those of the hiring team? The size of the solution follows that of the problem, which must therefore be described clearly.

> They're just looking at the size of the problem and comparing those

## A problem is next-level if you wouldn't give it to a junior

*16:04 · Steve Huynh · criterion · Promotion and levels*

The solutions are often unglamorous, but knowing what to watch in production and anticipating operational problems takes experience. An internal service is still high stakes.

> It's just like you just need to be around production systems long enough to know what to watch out for, what's going to be an operational problem.

## Extending a framework without depending on the data source

*17:42 · Aaron · example · Engineering craft*

Aaron had three problems to solve: a dataset format independent of storage and able to handle multimodal, an inference abstraction to plug in other endpoints and clients (including a streaming production endpoint), and a redesign of the data flow. The scientists wanted to evaluate multiple datasets and models.

> I had like three problems to solve. Had to generalize the data set format to be agnostic to where the data set's stored

## Choosing S3 file mode over FSx or homegrown chunking

*19:26 · Aaron · example · Engineering craft*

To load large data into a SageMaker job, Aaron compared his own chunked download algorithm, FSx for Lustre (powerful but expensive) and S3 file mode. He went with the last one: cheaper, sufficient performance, no chunking code to maintain. He then wrote a document and passed on the method.

> Ended up going with S3 file mode just cuz it was cheaper than FSx. We didn't need the performance there and we didn't have to write our own algorithm.

## A reused document is evidence of lasting impact

*19:59 · Aaron · anecdote · Visibility*

After the service was transferred to another team, Aaron did a knowledge sharing session; he sees that his document is widely read and that the new team added many clients without modifying his abstraction.

> they didn't have to change what I did.

## Key follow-up on a technical story: "Why is it hard?"

*22:14 · Steve Huynh · question · Behavioral interview*

When a candidate describes a rework to extend a system, Steve asks why it is hard when a simple interface seems to suffice. The expected answer is about a cluster of constraints: not breaking what exists, tight deadline, disagreements about the degree of extensibility, particularities of the domain.

> So, the reason things are difficult usually are a confluence of constraints that you have, like the need to keep it up and running.

## Bring out the constraints (especially the deadline) to make the story hard

*23:50 · Steve Huynh · method · Behavioral interview*

Without constraints, the story sounds like "we'll get it done eventually". Find in your notes the deadline (e.g. three weeks, date promised without having been consulted) and the choice between hacking together a specific path or building something generic.

> What makes it hard is and you can go back to your notes or you know, think back on it, but probably given like 3 weeks to do something like somebody had signed a check.

## Improved version of the extensibility story

*25:29 · Steve Huynh · example · Behavioral interview*

"My manager wanted more flexibility on the data, multimodal, and to get out of a very specific Docker, with little time. I could hack something together or do a bit more; I designed something fairly robust and met the deadline. I no longer work on it, but I see that others have extended my code." The emphasis is on the choice and the lasting impact.

> whether I wanted to just sort of hack on or if there was an opportunity to do a little bit more.

## Extensibility versus simplicity: both were right and wrong

*26:34 · Steve Huynh · anecdote · Engineering craft*

Steve leans toward the extensible option, which costs more time and buy-in. A senior principal he was at odds with told him you don't know where you'll be in a year or along which dimensions to extend, and that an overly generic object will end up breaking. Nobody has the definitive answer: it's a bet you have to own.

> I tend to be on the extensible side, which tends to take more time and more buy-in and all of that stuff.

## Add concrete numbers and names to the result

*27:07 · Steve Huynh · advice · Behavioral interview*

Say for example that the target was three customers and there are now fifteen, and cite the exact models and versions added. Since you are still in the job, go and get the real numbers.

> So, you want to give some concrete numbers.

## "Tell me about a conflict with a coworker"

*27:38 · Steve Huynh · question · Behavioral interview*

Question asked to Aaron. It aims to see whether the candidate crushes others or knows how to move forward with people who think differently. Follow-ups: how did you move forward despite the disagreement (new arguments, new data, escalation, commitment), and what was the framing.

> Tell me about a time you had a conflicts with a coworker.

## "I avoid conflicts, I don't have a story"

*28:12 · Aaron · example · Behavioral interview*

Aaron explains that when there are two defensible designs, he lets the passionate coworker win, and so finds no real conflict. Steve answers that this very situation can make a very good story, provided you show the assessment of the stakes.

> if you're really like passionate about this approach, I'm willing to just like go with what you think.

## The conflict question checks that you make progress despite disagreements

*29:17 · Steve Huynh · criterion · Behavioral interview*

Capable people are bound to diverge. The interviewer wants to rule out the stubborn one who never changes their mind and turns everything into a battle. Sometimes you must insist, sometimes give in; the important thing is to show that you move forward.

> But we need to demonstrate that we make progress despite differences of opinion.

## Present the opposing point of view as rational

*30:22 · Steve Huynh · method · Behavioral interview*

Explain "I wanted to do it this way for X, Y, Z" and "they did for A, B, C." Avoid the story "they wanted to do the stupid thing, I pushed through the right one and everything went well." Then show how things moved forward.

> a rational person can also take a difference of opinion with you and it it's not like this guy is stupid.

## The disagreement you choose reveals your level

*30:53 · Steve Huynh · criterion · Behavioral interview*

A conflict over tabs versus spaces proves nothing. Choose a disagreement with a person and on a subject that show the target level (with a senior engineer, or setting the reality on the ground against an "armchair" principal who doesn't see the details).

> Now, what I'll say is like the difference of opinion kind of gives people a view into how what level you're at.

## While you're in the job, write your future interview story through your actions

*32:31 · Steve Huynh · advice · Visibility*

A problem in progress can become an excellent story: you can act to build it, for example by resolving a cross-team blocker yourself.

> you get to write the story right now with your actions.

## Generalize the story so that a non-technical person understands it

*33:04 · Steve Huynh · method · Communication*

Remove the project names and the internal details of the LLMs and tell it as you would to a person who is merely technology adjacent.

> it's good to generalize it because it needs to pass that test of somebody that's technology adjacent, right?

## Resolving a cross-team blocker at your own level proves the senior level

*38:03 · Steve Huynh · criterion · Promotion and levels*

When a team has its own roadmap and you have goals that conflict with it, getting it to move yourself shows you're at least senior. Going through your product manager or your management chain gives a weaker example of influence than direct contact with your counterpart.

> cuz I think if you were able to resolve it from your level

## When escalating, present the request as low-risk and good for the customer

*39:09 · Steve Huynh · advice · Leadership*

Aaron's case: another team refuses to integrate a new inference platform. Frame the escalation this way: we do the work for them, the customers win, there is hardly any downside, you just have to let us do it.

> Yeah. When you escalate, just making sure that it's just like, "Hey, we're just going to do it for them and it customers are going to be better off for it.

## Example of a conflict story: SQL versus NoSQL

*41:23 · Steve Huynh · example · Behavioral interview*

"I wanted SQL: range queries, indexes unknown at the start, relational data to join. The team wanted Dynamo, a table in three seconds, with no complex schema or approval to get." Nobody is right: you show the reasons on both sides (Dynamo offers global tables and DAX) and then how things moved forward.

> Who's right? Nobody's right. I have my reasons for wanting to do this.

## Closing the conflict story: move forward, without triumphalism or demonizing

*42:29 · Steve Huynh · method · Behavioral interview*

Possible outcomes: escalation with an objective third party, a reversible decision (two-way door) that can be migrated later, or disagree and commit. Don't invent a success with applause, don't come across as stubborn, don't vilify the other side.

> Obviously, it resolved in some way. So, we don't want to lie and just be like, again, you know,

## Choose your battles according to the severity of the consequences

*43:02 · Steve Huynh · criterion · Leadership*

If the consequences are tolerable: disagree and then commit (disagree and commit). If a mistake would be unacceptable: make an issue of it. The story must show that you assessed the stakes.

> this was not the hill that I wanted to die on because the consequences weren't as bad.

## Steve's book: don't cheat about effort, aim for fit

*44:06 · Steve Huynh · anecdote · Behavioral interview*

A first draft of his book advised talking about working nights and weekends; readers found it toxic. His conclusion: the interview is for showing fit. If you care about balance and the company has none, it's not a matter of storytelling, you're better off not going there.

> And what I came down to is like, no, you just want a good fit.

## Conflict-averse: choose a culture that will not crush you

*45:13 · Steve Huynh · advice · Career choices*

Some cultures look for people ready to fight in the mud for a long time, and an accommodating profile would get crushed there. It may be better suited to a more relaxed company, and those who are willing to sacrifice everything (often in their twenties) need to find the companies that expect it.

> I do worry a little bit that like there are certain company cultures that you just get completely steamrolled,

## Show a thoughtful concession, not submission

*45:46 · Steve Huynh · example · Behavioral interview*

Don't say "I do what the other person wants." Say: "I evaluated it, and it wasn't that important" when the options are equivalent. Aaron, who avoids conflict, can tell about a disagreement this way without seeming passive.

> But, I evaluated it and I was like, "You know what? It's really not that important."

## Getting coached helps shape your stories

*47:28 · Aaron · opinion · Behavioral interview*

Aaron says these nuanced questions are hard to work on alone and that the opinion of a very experienced person helps a lot. He also said he used to tell his stories differently every time; the framing of the problem, especially for someone outside Amazon, was what made it click.

> it's tough to learn by yourself with these things.

