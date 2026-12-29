# I Coached a Security Engineer Through His Failed Meta Interview (Live)

[Watch the video](https://www.youtube.com/watch?v=_aUO6n-m4pM) · 37 takeaways

## Improvising "tell me about yourself" leads to digressions

*1:41 · Muhan · anecdote · Behavioral interview*

In a Meta loop for a mid-level security position, Muhan had stories but had prepared neither the introduction nor the answers: he went off on tangents and felt a bit caught off guard on almost every question.

> I did kind of wing the entire thing.

## First version of his introduction: background, tools, and only then the results

*2:14 · Muhan · example · Behavioral interview*

He strings together years of experience, a static analysis pipeline with Claude, a detailed write-up, CVEs, then pentesting at his former employer and AWS. The content is judged rather good, but the results come after the process and the third point, AWS, says nothing about him: it should be reordered results first and end on motivation.

> my experience is mostly in application security.

## "Tell me about yourself": name and job, then three essential things about yourself

*3:20 · Steve Huynh · method · Behavioral interview*

Clearly say your name and what you do, then give the three most important things to remember. For Muhan, Steve proposes: the CVEs found, the major vulnerabilities discovered in pentests for big customers, then the passion for security. The third point works better as motivation or a distinctive talent than as a general technical skill.

> basically you have like the opportunity to give like three things about you that are the most important things about Muhan that people should know.

## Start with the result, not the tool: "I found seven CVEs"

*3:54 · Steve Huynh · example · Behavioral interview*

Bad: "I built a pipeline with a static analysis tool and Claude", and only then the CVEs found. Better: "I found seven CVEs in WordPress plugins, four public, three not yet, and I'm helping to fix them". Telling the process even diminishes the feat, because these tools seem easy to use. The number must remain factual.

> tell people like how you found it instead of like starting from the beginning

## Cite the impact of a pentest even without being able to name the client

*7:11 · Steve Huynh · advice · Behavioral interview*

Don't drown the result under several sentences: say that you found injection flaws at a confidential client. At Amazon, many flaws reported by contractors were of no interest, whereas an injection allowing code execution on a server stopped everything: highlighting the severity sets you apart.

> I would highlight the fact that you found some major vulnerabilities during those that pen testing

## Define yourself by what motivates you rather than by a generic skill

*7:43 · Steve Huynh · advice · Behavioral interview*

"I know AWS well" doesn't define a person. Replace that point with what drives you and what you are naturally good at, for example: security as a puzzle, the desire to harden systems, doing it in your free time. With equal skills, the passionate one gets hired; the AWS skill can go on the resume or in a question at the end of the interview.

> instead of highlighting a skill >> especially if that skill is like general purpose like hey I understand AWS I don't think AWS skills define you

## With equal technical skill, the one hired is the one the craft defines

*9:18 · Steve Huynh · criterion · Behavioral interview*

Between a candidate who says they know AWS well and another who lives pentesting, including in their free time, you take the second. The passion must be real; it also shows culture fit.

> Suppose there are two candidates. They are both equal in terms of the tech.

## "What is your strongest story?", then dig into the underlying problem

*12:05 · Steve Huynh · question · Behavioral interview*

Steve asks for the strongest story (here initiative or leadership), then follows up: what was the fundamental problem solved? The follow-up reveals that Muhan made a test possible, and documented it for everyone, rather than just saving time.

> what's your strongest story?

## The scope of a story must match the target level

*15:19 · Steve Huynh · criterion · Behavioral interview*

Muhan's story (a wiki explaining how to test IPv6 through an EC2 instance) shows initiative and documentation, but only touches 5 to 10% of test cases: it is a really good junior story. For a mid-level position, aim for something like half of the tests, speeding up all tests or changing a broader process.

> I think that that story is a really good junior engineer story.

## Second story: a dependency tool brought from 15 minutes down to 1

*17:00 · Muhan · example · Behavioral interview*

Situation: a tool checked each dependency against an online database that throttled it. Action: he discovered that there was an API instead of the scraped website, and rewrote the program (then added a cache). Result: one minute instead of 15. It is a clear quantified result, judged between junior and mid-level as long as the team context is missing.

> I rewrote the program to handle that API and and ran like in one minute now instead of 15.

## Set the team context before the technical action

*17:00 · Steve Huynh · method · Behavioral interview*

Start with the human situation: "pentesters are good at finding flaws, not necessarily at writing their tools; someone had cobbled together a Python script that collected dependencies and kept getting throttled". This backdrop gives meaning to what the candidate did next.

> I think maybe some context around the culture on the team might help.

## Elevate a technical story by showing that you changed the team culture

*19:09 · Steve Huynh · example · Behavioral interview*

Facts: a homemade dependency-checking script scraped a website, was throttled and took 15 minutes. Muhan found the API, rewrote it (1 minute) and added a cache. Proposed framing: "the whole team waited for the limit to clear and reran later; I showed that you could call the API and cache, and the problem disappeared". It is the change of habit, more than the Python code, that elevates the story.

> everybody else on the team was just like waiting for the request to go through

## To reach the mid level, tie the story to a process change

*19:42 · Steve Huynh · advice · Behavioral interview*

Even with the culture angle, Steve rates the script story at 1.5 or 1.75 on a scale where security engineer 3 would be senior. He suggests looking for the broader review of which dependency checking was one step and what changed in it. If it is the best story available, it remains acceptable.

> I think for mid you would probably want to do couple that with like a process change as well.

## "Tell me about an initiative or a moment of leadership": what it looks for

*20:15 · Muhan · question · Behavioral interview*

The question aims to find out whether the person proactively solves problems. The frequent difficulty: many small or medium improvements and no big one, hard to blend into a single story.

> they're basically looking are you the kind of person that proactively looks uh to solve problems

## Muhan against distractions: blockers, reading, meditation

*21:56 · Muhan · anecdote · Productivity*

Interrupted by Reddit, YouTube and messages, he was finishing his work from 7 p.m. to 10 p.m. and was close to burnout. He applied small changes, mostly inspired by Atomic Habits: blockers on phone and computer (an app that charges about two dollars to open Reddit), a dietary supplement and meditation.

> I would basically have to like start at like 7:00 p.m. and work until 9:00 p.m. or 10:00 p.m.

## Question about the biggest weakness: origin of the realization, actions under way, without sabotaging yourself

*23:01 · Steve Huynh · method · Behavioral interview*

Answer two things: how did you know it was a problem, and what are you doing now to fix it. Good triggers: feedback from your manager, or noticing that you had to log back on in the evening to finish. Be careful not to paint yourself unnecessarily in a bad light. The question is at bottom about the ability to reflect and improve.

> One thing that we need to be careful about is that we don't unnecessarily paint ourselves in a in a negative light by answering this question.

## Some admissions disqualify: anything suggesting that you do personal stuff at work

*23:34 · Steve Huynh · criterion · Behavioral interview*

Mentioning Reddit, scrolling or LinkedIn makes people think the candidate doesn't separate personal life and work, an admission closer to "I have an addiction problem" than to an area for growth.

> oh, this guy actually isn't very well calibrated between like personal and work life.

## Another wording: "I drop my task as soon as someone asks me a question"

*24:38 · Steve Huynh · example · Behavioral interview*

"Someone asks for my help and I drop what I'm doing to help them. It's bad for two reasons: I don't make progress on my work and I pay a context-switching cost; the other person gets what they want at my expense." The weakness is real without devaluing the candidate.

> I will drop what I'm doing and go and help them.

## "Distraction" weakness: talk about interruptions and notifications, not Reddit

*25:42 · Steve Huynh · example · Behavioral interview*

Bad: "I'm on Reddit and YouTube at work", which signals a confusion between personal and work life (citing LinkedIn too). Better: "a notification forces me to switch context immediately; I deal with it in three ways: blockers, supplement, meditation". You stay honest, without lying, by choosing a diplomatic wording.

> notifications just force an immediate context switch for me.

## "What are you learning, how are you trying to better yourself?"

*27:20 · Steve Huynh · question · Behavioral interview*

Steve doesn't much like the biggest weakness question, but variants about learning and progress are asked. They seek to measure the capacity for self-reflection and improvement; you must be honest without giving details like "I hang around on YouTube all day".

> they might ask questions about like what you're learning or how you're trying to better yourself.

## "Tell me about a difficult coworker": the question Muhan dreads

*27:20 · Muhan · question · Behavioral interview*

He fears the questions that force you to speak badly of someone: a bad experience with an employer or coworker who wronged him. Steve proposes starting from a real conflict and then rewording it with coaching.

> I think it's sort of questions where I might have to talk negatively about someone.

## Muhan's raw dilemma: a client who wanted flaws at all costs

*30:37 · Muhan · anecdote · Behavioral interview*

A client wanted a pentest in one day (instead of four or five) to use it against another contractor and break the contract, hinting at more business down the line. Muhan judged that lying was unethical and also against his own interest, since another tester could check. After negotiating up to a day and a half and extra hours, he found only one low-severity flaw.

> even from a self-interest perspective, it makes no sense.

## Tell a conflict while leaving the other person reasonable

*31:42 · Steve Huynh · method · Behavioral interview*

Present the other person as having understandable motives, asking for something that made you uncomfortable, then how you refused and moved forward despite the disagreement. Avoid "he was sleazy and I said no". Assume good intent: someone who wants the best for their company is not a villain.

> you want to frame it as though the other person was still being reasonable

## A hero-versus-villain story marks you as a risk

*33:20 · Steve Huynh · criterion · Behavioral interview*

The other party is not there to give their version: the recruiter wonders whether you aren't the problem and whether they will be the next "villain". The interview is not a court; they have little time and are evaluating your behaviors. State the facts without judgment, then what you did.

> whenever there's a conflict story, the other side isn't there. So they can't litigate.

## Model dilemma story: the client who wants a 4-day test in 1 day

*35:28 · Steve Huynh · example · Behavioral interview*

Context: a client unhappy with another contractor quickly needs vulnerabilities to break the contract. Dilemma: "it's my name and the company's name on the report, we can't fit 4 days into 1". Action: propose a day and a half with a reduced scope, do it. Result: a single minor vulnerability, disappointed client, but no botched report signed. The story is good because it has neither hero nor villain.

> It's my name. It's my professional name and it's our company's name that we put against these tests.

## Set a boundary by offering what you can guarantee

*36:36 · Steve Huynh · method · Communication*

Say frankly that you can't approve a test with 25% of the time needed, then offer a realistic alternative: a version with 25% of the scope, presented as such. You refuse the false guarantee, not the person.

> I can't put a a stamp of approval on a test that like you literally have only given me 25% of the time to run.

## The conflict question tests how you will deliver bad news internally

*37:42 · Steve Huynh · criterion · Behavioral interview*

At Meta or Amazon, an internal pentester's partner is a development team, not a shady client. Steve says he didn't get along well with many security teams that blocked his development work. The developer who asks "can we ship anyway?" is not a villain, and treating them that way worries the interviewer.

> And so I think part of that question, if they were to ask it to you, is basically like, hey, are you going to be the villain?

## Faced with an unreasonable person, tell of a professional reaction

*39:52 · Steve Huynh · example · Behavioral interview*

You will meet painful people; the interviewer wants to know whether you collapse, blow up or stay professional. Good form: "a vendor had very unreasonable demands; I told them so and we went to another one". The behavior matters more than the judgment passed on the other person.

> What you want to do is you want to be a pro. You want to be a professional.

## A candidate who threw his team under the bus, and whom Steve didn't want to hire

*40:26 · Steve Huynh · anecdote · Behavioral interview*

Early in his career as an interviewer, Steve asked a candidate coming from a CDN about a production incident: in his story, he was right and his coworkers were idiots who were lucky to have him. Steve imagined himself in their place, becoming the villain of his next story, and didn't want to work with him.

> He just threw his team under the bus.

## Frame a disagreement at work as professional, not moral

*42:38 · Steve Huynh · advice · Communication*

For Steve, morality is about good and evil, professional ethics about correct and incorrect, and almost nothing at work is a matter of morality. Saying "I don't cross that professional line: I don't sign off on what I can't guarantee, but I can do a reduced version" asserts a boundary without condemning anyone.

> Nothing you do at work is really moral, right?

## Should you act enthusiastic in an interview?

*43:43 · Muhan · question · Behavioral interview*

Muhan asks whether showing much more energy than usual isn't play-acting. Steve's answer: you need to make up for what nervousness and the camera take away, while remaining yourself and without inventing anything.

> I guess it just seems kind of fake

## In an interview, raise your energy: nervousness and the camera take away about three points out of ten

*44:17 · Steve Huynh · advice · Behavioral interview*

An energy felt as 7 is perceived as 4, because of nervousness, hard questions and judgment. So you need to overdo it a little to get to your normal level, without lying or playing another character.

> you came in with an energy of seven, they pick up a four.

## Adapting your register to the interview is not being fake

*45:25 · Steve Huynh · opinion · Behavioral interview*

You speak differently to your mother, your manager, a coworker or your partner without ceasing to be yourself (no swear words in front of your mother). In an interview, the question is how to be the most genuine version of yourself given the professional context.

> how can we within the context of this interview >> be the most genuine person that we can be.

## People want to work with enthusiastic people: let the passion show

*45:57 · Steve Huynh · criterion · Behavioral interview*

Muhan said he loved security as a puzzle and practiced it in his free time: this contagious enthusiasm must come through. It is not faking, it is bringing to the surface what already exists. Conversely, one-word answers and a nervous look suggest someone who drags the mood down, even if technically good.

> Generally, people want to work with other enthusiastic people, >> right?

## Practice by filming yourself on "tell me about yourself"

*47:02 · Steve Huynh · method · Behavioral interview*

Turn on the camera, answer the question, then watch the recording: you see the lost energy points and adjust. Steve says he recommends this in his book too.

> turn the camera on >> and answer the question tell me about yourself

## Make up for your energy without lying or betraying yourself

*47:36 · Steve Huynh · advice · Behavioral interview*

You never lie and you don't act the opposite of your character. But someone who smiles little and loses another three points looks depressed; raising the energy only corrects the effect of the environment.

> You never want to be factually incorrect, right? You never want to lie.

## Doing well on the technical part is not enough: Muhan failed the behavioral at Meta

*49:14 · Muhan · anecdote · Behavioral interview*

Muhan, with about three years of experience in application security, did well on the technical part at Meta but failed on the behavioral, which he had improvised with STAR and a question bank. He takes from this that you need to put forward stories with more responsibility and remove the details that mislead the interviewer.

> my performance of behavioral interviews is definitely at least cost me one significant opportunity

