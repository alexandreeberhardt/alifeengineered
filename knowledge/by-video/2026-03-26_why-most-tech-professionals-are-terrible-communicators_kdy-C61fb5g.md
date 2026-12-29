# Why Most Tech Professionals Are Terrible Communicators

[Watch the video](https://www.youtube.com/watch?v=kdy-C61fb5g) · 9 takeaways

## A stalled career often comes from the way you communicate, not from technical skills

*0:00 · Steve Huynh · opinion · Communication*

People build up to their conclusion instead of starting with it, and give everything they know when two sentences were enough. Steve, nearly 20 years at Amazon and then principal engineer, says he has coached thousands of engineers on this problem. The first technique, if you keep only one: say your point first.

> You're building up to your point when you should be leading with it, and you're giving people everything you know when all they needed was two sentences.

## BLUF: put the conclusion first (bottom line up front)

*0:33 · Steve Huynh · method · Communication*

Picture a pyramid with the point at the top and everything else in support. Before explaining, ask yourself what your point is and say it first; the details come if people ask for them. A sign that you started from the bottom: after 3 minutes, you say "basically, what I mean is...". Practice with nothing at stake: put the request or the conclusion in the first sentence of your next email.

> Instead, use a simple framework called BLUF, bottom line up front.

## Answer a VP who asks why deliveries are slowing down

*2:12 · Steve Huynh · example · Communication*

Bad: recounting chronologically the accumulated shortcuts and the authentication module; the VP asks the question again. Good: "Delivery has slowed down because of technical debt, especially in authentication. We need about 6 weeks of cleanup to get our velocity back; I propose pausing one workstream next quarter." The VP objects, and the details (prototype, six dependent services, SSO and MFA requested) then come out at their request. Chronological order feels natural because you lived it, but the audience wants the answer.

> Feature delivery has slowed down because we've accumulated too much technical debt, especially in the authentication module.

## Just-in-time context: give only what the situation requires

*5:33 · Steve Huynh · method · Communication*

We over-explain because leaving out nuances and edge cases feels sloppy. But a complete explanation and a useful explanation are almost never the same thing: the other person wants to decide or move to the next step, not reach your level. Find out what they want to do and give them exactly enough.

> But a complete explanation and a useful explanation are almost never the same thing.

## Explain technical debt to a product manager

*6:38 · Steve Huynh · example · Communication*

Bad: a taxonomy (deliberate debt, accidental debt, bit rot) applied to three systems. Good (continued at 7:11): "we took shortcuts to ship fast and they are slowing us down; the worst is authentication, meant to be temporary, which six services depend on; SSO and MFA, which customers expect, have become multi-month projects". The first version shows what you understand, the second gives the PM what they need.

> Your PM needs to know how to talk about this in a planning meeting. They did not need a taxonomy of debt types.

## Write down what the person must do with the information and filter with it

*7:44 · Steve Huynh · method · Communication*

Complete, in writing if needed: "what this person needs to do with this information is ___". Any context that doesn't serve that need is removed; you can add it if asked. The goal is to reduce the gap between what you say and what the other person understands.

> What does this person need to do with this information? Literally write it down if you have to.

## Zooming in: go deeper one layer at a time

*8:18 · Steve Huynh · method · Communication*

Start from what the other person already knows, go down one layer, split it into two or three categories, choose the one that matters, dig into that one only and repeat until they can move to the next step. In practice, three or four sentences. Unlike a bottom-up explanation, you don't try to build the complete picture, and it doesn't amount to oversimplifying.

> You take someone from what they already know to what they need to know one layer at a time without losing anything important.

## Explain a tensor to a front-end engineer in three zooms

*9:26 · Steve Huynh · example · Communication*

The mathematical definition (tensor product of vectors and covectors) is correct but useless for reading the PyTorch documentation the following week. Start from the vector (a list of numbers), then the matrix (rows and columns), then the cube and beyond: a tensor is an array with several dimensions. Formal precision will come later if necessary; understanding comes first.

> They can code. They know data structures. They know what a vector is, but they do not have a math PhD.

## Brief a new manager on the drop in velocity

*11:04 · Steve Huynh · example · Communication*

Zoom 1: velocity has dropped because of technical debt. Zoom 2: the debt is in three systems and authentication hurts the most. Zoom 3: a prototype from three years ago that six services depend on, so any change requires coordinating all six and a one-week feature takes three. He can then decide.

> You started where they were, not where the problem started.

