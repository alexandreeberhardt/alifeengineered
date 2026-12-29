# Shipping Faster Without Working Harder (Here’s How)

[Watch the video](https://www.youtube.com/watch?v=gZv6QSUZNQg) · 11 takeaways

## The best engineers try to get blocked as early as possible

*0:00 · Steve Huynh · opinion · Productivity*

Most of a project's time is spent waiting: access, approvals, replies, or you find out too late that the requirement wasn't clear. The "10x" engineers Steve saw at Amazon did not necessarily work more hours; they eliminate almost all of that waiting by running into obstacles early.

> They try to get blocked as quickly as possible.

## Test the connection on day one instead of setting up meetings

*1:38 · Steve Huynh · example · Productivity*

To access another team's database, the reflex is a meeting with security, days of waiting and action items, without knowing whether it works. Better: on day 1, a script that attempts the connection on port 443. If it succeeds, you avoid the meetings; if it fails, you have the error log and a way to verify access. He himself lost two weeks to a firewall that hadn't been updated and then a wrong schema.

## Proof of failure: no "blocked" without an error message

*2:12 · Steve Huynh · method · Productivity*

A theoretical blocker is anticipated; a real blocker is when the system physically prevents you from moving forward. Before declaring yourself blocked, try to connect and screenshot the access denied screen. For a decision, write that you are going to proceed unless there is a reasoned objection now.

> Never declare yourself blocked until you've triggered an error message.

## Coding against an API that doesn't exist yet

*3:50 · Steve Huynh · example · Engineering craft*

Instead of waiting for the other team's design document, he wrote the client, defining the contract he wanted, and ran it. The delivered API differed a little, small adjustments, but his code revealed problems the very day it went live. About two weeks saved.

> I wrote the client code assuming the API already existed. I defined the contract that I wanted and I tried to run it.

## Waiting for certainty is the most expensive form of research

*4:24 · Steve Huynh · advice · Productivity*

Error messages are free, speculation costs weeks. If the requirements are likely to change, build what you understand now to force the conversation: at worst you learn something, at best it's already done.

> Waiting for certainty is the most expensive form of research. Error messages are free.

## Escalating revealed that all that was missing was a cable

*5:30 · Steve Huynh · anecdote · Manager and office politics*

His ticket for installing a server rack was lying dormant; reminders, then a message to the group's manager, with no reply. A coworker went to see the technician at the data center: he didn't have the right cable and his manager was on vacation. They bought the cable on Amazon; with polite messages, the ticket would have waited for weeks.

> My escalation wasn't rude. It was the only way to discover the actual problem

## Progressive escalation when the delivery date is threatened

*6:05 · Steve Huynh · method · Manager and office politics*

With proof of a blocker, you aren't asking for a favor, you are reporting a malfunction. Open a ticket or write to the project manager with the precise error, forward to their manager if there is no reply, then to the level above. Continue until a leader says that missing the deadline is acceptable, and get it in writing to cover yourself.

> Don't stop until someone in leadership tells you that missing the deadline is okay.

## Tackle the part you understand least first

*6:38 · Steve Huynh · advice · Productivity*

People put off the unknown and work on what they've mastered, when later is the most expensive time to learn: day 1 confusion leaves you time, day 90 confusion costs you the deadline, your nights and your weekends.

> Day one confusion gives you the most time to figure it out. Day 90 confusion costs you the deadline

## The research spike: throwaway code to understand

*7:43 · Steve Huynh · method · Engineering craft*

For recurring billing with a poorly documented vendor, he wrote no production code for two weeks, only a throwaway prototype to get a test payment through in sandbox. He deleted it, then wrote the integration with tests in 4 hours. The criterion: if you cannot explain it to a junior, you are not ready to write production code.

> The goal is to write trash code that proves that you understand how the system works.

## Burnout comes from friction and the final sprint, not from speed

*8:49 · Steve Huynh · opinion · Mindset and balance*

The most exhausting thing is friction: context switches, waiting, meetings. The slow one lets himself get blocked then sprints toward the deadline; the fast one is like an elite marathon runner who has eliminated waste and holds a sustainable pace. It's the same work moved earlier, when it costs less and is less stressful.

> They've allowed themselves to be blocked until they can't wait any longer. Then they exhaust themselves sprinting

## Going from waiting to making things happen earns a "bias for action" reputation

*9:55 · Steve Huynh · criterion · Promotion and levels*

Moving work forward makes you deliver more and gives you a reputation for acting. Getting more work than your peers means you're operating at a higher level, sustainable if the pace is. He points out that all of this is useless if your work isn't visible.

> If you get assigned more work than your peers, then guess what? You're operating at a higher level than your peers.

