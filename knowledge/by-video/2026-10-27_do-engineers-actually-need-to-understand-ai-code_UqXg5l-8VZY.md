# Do Engineers Actually Need to Understand AI Code?

[Watch the video](https://www.youtube.com/watch?v=UqXg5l-8VZY) · 9 takeaways

## Ignoring the fundamentals can work for 2 or 3 years, not necessarily after

*0:32 · Demetri Spanos · opinion · AI*

In the short term, models are progressing so much and "AI native" profiles are so sought after that you can do without low-level understanding. Beyond that, it is speculative: a risk of no longer knowing how to evaluate AI answers on tasks above junior level.

> I think you could at least in the very short term like the next two or three years you could just ignore all that stuff and it would probably work

## Senior decisions have long-lasting consequences that are hard to measure

*1:39 · Demetri Spanos · criterion · Promotion and levels*

A junior task (a feature, bugs) has a clear success. When you're more senior, you choose systems to adopt whose effect is hard to isolate (rewriting in Rust: is the gain due to the language, the rewrite, the load?). That's where intuition counts.

> the systems that you choose to to integrate or adopt those systems have long-term consequences that are harder harder to measure.

## Understand at least one level below the one you work at

*2:12 · Demetri Spanos · advice · Engineering craft*

Intuition about a system comes from there. In Python: know what the interpreter does, its built-in structures, the memory of a dict versus a list.

> that's coming from you having an understanding that's at least one level below wherever you're working.

## Whether to read the generated code or not depends on personality and on the work

*4:58 · Demetri Spanos · opinion · AI*

The guest reads the code: in mathematical computing or AI internals, a minus sign or an integer instead of a float does not show in the outputs. Other brilliant people generate and test with a test suite. Among his clients, it is more a personal choice than a management one.

> those are all things that are very subtle and you have to read the code to verify the correctness

## Whiteboard test: being able to draw your system

*5:32 · Steve Huynh · criterion · AI*

A question put to the guest, attributed to Mitchell Hashimoto: understand your system well enough to draw it on the whiteboard, with the role and interactions of each component. The guest considers this very reasonable.

> you should understand how your system works such that you could actually whiteboard the system out and talk about what each one of the components do

## Keep control levers over the project

*6:37 · Demetri Spanos · method · Engineering craft*

Bad case: 100,000 generated lines, no idea of the subsystems, the schema or the services. Good case: knowing that the latency comes from three components and how to act, where to place a change. Ask yourself what knobs and dials you have in your mental model.

> What knobs do you have?

## Make the director prefer going through you rather than through AI

*9:53 · Demetri Spanos · advice · AI*

The value is the understanding that lets you act better than someone who types "improve P95 latency" into an LLM. Without falling into hoarding information to protect yourself. The guest sees this holding for at least 5 years.

> make sure that someone at the director level still prefers to route that through you rather than routing it directly to the AI.

## Read the code and know the architecture to keep your edge

*11:00 · Demetri Spanos · advice · AI*

Be able to tell the director that you have read the code, that you understand the architecture and where to direct the LLM. But AI's informal judgment is improving, and we do not know by how much.

> the director wouldn't know to do that.

## People delegate to trusted humans who propose options

*12:07 · Demetri Spanos · criterion · Promotion and levels*

A senior says for example: "we need to improve P95" and expects five avenues from a more junior person, in order to weigh the business impact (cloud cost included). Stay useful to those who want to delegate.

> try to make sure that you remain useful to the people who would like to delegate to you

