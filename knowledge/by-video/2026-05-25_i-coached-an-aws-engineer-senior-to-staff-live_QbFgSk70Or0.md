# I Coached an AWS Engineer Senior to Staff (Live)

[Watch the video](https://www.youtube.com/watch?v=QbFgSk70Or0) · 37 takeaways

## The three things to fix in an interview: answer the question, show your level, make the scope visible

*0:33 · Steve Huynh · method · Behavioral interview*

Steve coaches Ahmed, a former AWS senior with 12 years of experience aiming for staff, on three points: actually answer the question asked, tell stories that signal staff rather than senior, and communicate the scale so the impact is understood. Having the material is not enough if you tell it badly.

## The typical fear: not knowing what the interviewer is looking for

*0:33 · Ahmed · example · Behavioral interview*

Ahmed has many situations in mind, but doesn't know which one fits, and wonders in the middle of the story whether he is still answering the question. This problem of choice and framing is the starting point of the coaching.

## "Tell me about yourself", then how long at this level

*1:41 · Steve Huynh · question · Behavioral interview*

The mock interview starts with "Tell me about yourself", followed by factual follow-ups: how long have you been a senior, how long at such and such place. They establish the level and the path before the behavioral questions.

> to start off, can you tell me about yourself

## "Tell me about a conflict with a coworker or a manager"

*2:47 · Steve Huynh · question · Behavioral interview*

Question asked for a staff position, with follow-ups: what was the conflict, was the other person senior, what was the actual trade-off, why did you escalate. It seeks to see the level of the stakes and of the people involved, and whether you know how to move forward despite disagreements.

> Tell me about a time you had a conflict with a teammate or a manager.

## Open the story with a headline sentence that sums it up entirely

*6:41 · Steve Huynh · method · Behavioral interview*

Most people lose the interviewer by piling up context about the company, the team and the technology. The first sentence must state the problem, your action and why it matters. This confirms that you understood the question and announces where you are going.

> You want to flip that around.

## Example of a good headline sentence

*7:15 · Steve Huynh · example · Behavioral interview*

"I discovered that our processing delays came from database locks and not from the network as everyone assumed, and I redid the update logic, which made the system 16 times faster." The sentence contains the problem, the action and a quantified result. After that, pause and let the interviewer steer.

> Your goal is to name the problem you faced, the action you took, and why it mattered.

## Write the interviewer's notes backwards

*7:49 · Steve Huynh · method · Behavioral interview*

Give them the sentence you want them to write down, then stop and let them steer what comes next.

> The trick is that you want to reverse engineer the interviewer's notes.

## After an answer: "How do you think you did? Is this a staff-level example?"

*7:49 · Steve Huynh · question · Behavioral interview*

Steve has the candidate self-assess before giving his opinion, then asks what level a third party would assign to the answer. This shows whether the person can distinguish mid-level, senior and staff.

## Every answer reveals your level, whatever the question

*8:23 · Steve Huynh · criterion · Behavioral interview*

Any type of conflict will do; the interviewer infers the level from the content. Test to run: if a stranger heard only this answer, what level would they assign? Ahmed's story, settled by a senior who sided with him, sounded mid-level: not senior, even less staff.

> for any question, your answer will tell you what level the other person is.

## The level of the people in disagreement signals your level

*10:34 · Steve Huynh · criterion · Behavioral interview*

A disagreement with a principal shows that you can stand up to a principal; with a mid-level engineer on a design detail, the stakes are mid-level. Steve cites his disagreement with a vice president outside his chain, which suggests a principal. Choose the conflict at the highest level of your experience.

> the level of the belligerence, if you will

## In a conflict, show how the other person could have been right

*11:41 · Steve Huynh · advice · Behavioral interview*

Stories where you are obviously right are weak. The question serves to find out whether, among brilliant people, you make progress despite disagreements instead of dying on every hill. At Amazon, his weekly meeting of principals and senior principals agreed on nothing.

> Stories where you're obviously right and they're obviously wrong, um they don't tend to be good stories

## Go down just one notch in detail to expose the actual trade-off

*12:48 · Steve Huynh · method · Behavioral interview*

"Complicated versus simple" is not a good framing: say what was at stake (here data loss, keeping the old values). There is no need to go all the way to the strong consistency versus eventual consistency debate.

> What was the actual trade-off?

## Rewording of a disagreement between two rational positions

*14:26 · Steve Huynh · example · Behavioral interview*

Context: a control plane system where customers define values. "I wanted a more robust system that keeps the old values to be able to roll back, with guardrails; my coworker wanted to trust the customers, avoid overloading the team and add the complexity later." Both have an argument, which makes the choice real.

> why would we waste our time with that?

## Present escalation as a last resort, not as a victory

*14:59 · Steve Huynh · example · Behavioral interview*

Bad version: "we went to see the senior and he agreed with me", which is a red flag. Better version: I tried to settle this between the two of us, I collected data and showed it to him, he didn't budge, then I proposed that each of us plead our case before a senior. Doing your research only to prove you're right sounds bad; it's better to share the result with the person.

> why does everything need escalation?

## Give context just in time, starting with the conflict

*18:18 · Steve Huynh · method · Behavioral interview*

For a question about a conflict, go straight in with the disagreement and only add the context needed to understand it, at the moment it is useful.

> we want to do just-in-time con- context

## Rewording of a conflict with a principal

*19:25 · Steve Huynh · example · Behavioral interview*

"I thought my team could handle more data and load for the downstream customers, which would satisfy them; my principal thought that was their responsibility." Give just the necessary context, without explaining the data architecture. This framing alone, with you a senior facing a principal, sounds staff.

> we could manage a lot of the data and the workloads

## A "disagree and commit" where the rejected solution was eventually built

*20:29 · Ahmed · example · Behavioral interview*

Ahmed accepted not implementing his protection of the downstream services, while keeping the idea in his design. About two months after going into production, the downstream services couldn't handle the load and his solution was implemented.

> I disagreed on comment to that.

## "Does this story seem satisfying to you for the interviewer?"

*21:36 · Steve Huynh · question · Behavioral interview*

Ahmed cites the principles "have backbone, disagree and commit" and "are right, a lot". Steve answers that, as told, it is rather the principal who seems to have been right: naming a principle is not enough if the story doesn't demonstrate it.

## After a "disagree and commit", show that you made the decision reversible

*22:46 · Steve Huynh · method · Behavioral interview*

Say that you stated your opinion, that the decision was the principal's, then that you designed the solution to make it easy to go back if the traffic ended up falling to you. When the case occurred, the work already anticipated made the fix simpler. That's what makes the story shine.

> you turned it into a reversible decision.

## Close the loop with the person without judging the decision on the outcome alone

*24:29 · Steve Huynh · advice · Behavioral interview*

Don't rub the result in the principal's face. Go back to them: with what we knew at the time, did we make the right choice, and what should we take away? Information is imperfect, as in poker and not chess, and understanding this risk is a senior reflex.

> it's more like we're playing poker and there's some things that we see and some things that we don't see.

## If someone above acknowledges that you were right, put them in the story

*26:40 · Steve Huynh · criterion · Behavioral interview*

Ahmed had almost forgotten that the principal had come back to say they should follow his approach. If you claim you were right, you seem arrogant; when the other person admits it, it shows conviction and commitment. Don't end on "we followed that plan": the validation of your judgment is what the interviewer writes down.

> If you say it, you kind of sound arrogant and the interviewer starts wondering whether you're the difficult one to work with.

## "Tell me about a delivery under intense time constraints"

*27:14 · Steve Huynh · question · Behavioral interview*

Follow-ups: how many weeks, why was it hard, how many teams, how many P0s refused, how many delivered, what was the project, why that deadline. The question looks for the stakes, the real size of the challenge and your personal actions.

> tell me about a time you delivered under really intense time constraints.

## Working with several teams is not enough to prove the staff level

*32:16 · Steve Huynh · criterion · Behavioral interview*

Ahmed judges his story to be staff level thanks to the coordination. Steve only agrees if the numbers and the scope show it; the story had remained too general.

> if the numbers make sense and the scope makes sense

## Tell the deadline like a movie: show how impossible the situation is

*32:48 · Steve Huynh · method · Behavioral interview*

A story skimmed too quickly proves nothing. Establish from the start how aggressive the timeline is (for example 4 weeks) and the gap between that timeline and what had to be delivered. The more untenable the situation seems, the more impressive getting out of it is.

> Like how impossible of a situation are you in right now?

## Communicate the size with a relative comparison and telling numbers

*33:54 · Steve Huynh · method · Behavioral interview*

"Big", "huge" or story points say nothing. Say instead that a similar project had taken 4 months and you were given 1, or give the number of dependencies: 20 upstream and downstream teams in 30 days is obviously very tight.

> what I think would be helpful is to give like a relative size comparator.

## Story points communicate nothing outside the team

*34:28 · Steve Huynh · advice · Communication*

Their value depends on the team. To convey the size of a project, give the number of partners or dependencies instead.

> They don't mean anything.

## Quantify the gap between the P0s requested and the P0s delivered

*35:32 · Steve Huynh · method · Behavioral interview*

The initial list of priorities generally differs from the delivered list. Saying how many big features were pushed back (here three or four, each at least four weeks) and how many were launched (more than twenty) shows the scale of the negotiation.

> there's the initial list of P0s and P1s

## A solid delivery answer, on the actions side

*38:18 · Steve Huynh · example · Behavioral interview*

"We were doing heavyweight Scrum; given the timeline, I imposed Kanban with a single priority queue, assigned a part to everyone with immediate escalation if blocked to avoid spreading ourselves thin, then I went back to the stakeholders to cut the P0s." The actions are concrete and personal.

> because the the timeline was crazy, I came in and it was like martial law.

## Facing a deadline at risk: move the date, add resources or cut scope

*39:25 · Steve Huynh · method · Engineering craft*

It is basic project management expected of a senior. Added resources have a ramp-up time; if they do not arrive in time and the date is fixed, only the scope is left. Ask what is truly essential and what can follow right after as a "fast follow".

> if you can't add resources in time and you can't move the date, the only thing is to cut scope

## Set the stakes of a project in a few sentences

*41:04 · Steve Huynh · example · Behavioral interview*

"We were building a new incident management system for large-scale events; leadership didn't want to push it back anymore after years of postponements; everything had to be migrated into a new system that works from day one, in 4 weeks." Without this context, the interviewer doesn't see that the deadline is real.

> we weren't evolving a system. We had to lift and shift and build in like a net new system that had to work from day one.

## In the result, go beyond "delivered on time"

*41:36 · Steve Huynh · advice · Behavioral interview*

Add an early delivery, the absence of incidents, the "fast follows" actually done, or the measured satisfaction of partners, for example the congratulations from the 20 teams.

> when it comes to delivery stuff, the results, we want to do a little bit more than just be like we were able to deliver on time

## Split your biggest project into several stories

*42:41 · Steve Huynh · advice · Behavioral interview*

A 2-year project where you were a senior, tech lead and practically project manager can provide several distinct stories for different questions.

> we want to take like the biggest crowning achievements and we want to turn that into multiple stories if we can.

## On a two-year project, he held several roles at once

*42:41 · Ahmed · anecdote · Engineering craft*

On it Ahmed was a senior engineer, tech lead and backup project manager, working with a technical product manager to align the other teams he depended on. This combination of roles is what makes him choose this project as his best story.

> I had to play multiple roles.

## Add the last-minute obstacle that threatens the project

*46:01 · Steve Huynh · method · Behavioral interview*

After getting the project on track, tell what put it back in jeopardy: an assumption that didn't hold, a cut piece of scope that has to come back (here deduplication). Acknowledging that the other person was right and integrating the feature, with a design reduced to the essentials, makes the story more realistic. Real life is messier than stories that are too smooth.

> Life's a lot messier than these stories that we tell, right?

## Aim for an intermediate level of detail

*46:35 · Steve Huynh · advice · Behavioral interview*

Ahmed went from a summary that was too high-level to tiny details. Don't detail what every engineer or manager has experienced, such as haggling over requirements with a PM; reserve the details for the difficulty specific to your situation.

> for you you summarize too high of a level.

## "Which question do you fear the most, for lack of a story to answer it?"

*48:13 · Steve Huynh · question · Behavioral interview*

Steve presents the answer as the starting point of the best coaching: it reveals the hole in the repertoire of stories. The rest of the exchange is not in the public video.

## The three pillars of a good interview story

*48:46 · Steve Huynh · method · Behavioral interview*

One: easy to follow, with a headline of about 15 seconds then the core in about 2 minutes. Two: strong enough for the target level, because a mid-level story doesn't get a senior offer, even if well told. Three: adapted to what the company values, since the same story can succeed at a startup and fall flat at a big company.

> a mid-level story will not get you a senior offer, no matter how well you tell it.

