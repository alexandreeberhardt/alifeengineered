# Contract: A Life Engineered knowledge base

*The user wrote in French. His messages are translated here; the originals, word for word, are in [alifeengineered_fr](https://github.com/alexandreeberhardt/alifeengineered_fr).*

## 1. The request, word for word (2026-12-24)

Context, first message (work already delivered, the transcripts):
> without using sub-agents, get the transcripts of all the accessible videos of "a life engineered"
> find the right way to do it, you can use ardia
> then make an index file with the link to each video, and one txt or md file per video, with the transcript

Current request:
> ok perfect
> with the texts, I want to build a knowledge base that a skill imitating the youtuber can draw on
> so, for each video, you have to take the transcript and get the takeaways in a detailed way
> do it with sonnet medium sub-agents to limit the cost
> and then, sort all the takeaways by topic
>
> ask me questions before you start

The user's answers to the questions (options chosen):
> What should the skill be used for first? → "Advise me", "Simulate an interview" (option not chosen: "Write content")
> Guests' ideas? → "Keep, with the name" (each takeaway says who is speaking, doubtful cases marked)
> The 172 Shorts? → "Include and deduplicate" (1 to 3 takeaways per Short, duplicates merged when sorting by topic, keeping the links to all the sources)
> Language? → "French, quotes in English"

Along the way:
> don't forget to use /verification

## 2. The idea in one sentence (interpretation)

Detailed takeaways for each of the 299 videos, with source and author, sorted by topic, that a future skill imitating Steve Huynh will draw on to give advice and simulate interviews.

## 3. What is expected

| Expected | Quote it rests on |
|---|---|
| Detailed takeaways for the 299 transcripts | "for each video", "in a detailed way" |
| Extraction by Sonnet sub-agents, medium effort | "with sonnet medium sub-agents to limit the cost" |
| All the takeaways classified by topic | "sort all the takeaways by topic" |
| A format a skill can use | "that a skill […] can draw on" |
| Guests named, duplicates merged with all their sources, French with quotes in English | answers to the questions |

## 4. What the agent decided alone

| Decision | Why | What it excludes |
|---|---|---|
| Fixed list of 19 topics, a single one per takeaway | consistent sorting across agents | emerging topics, double classification |
| Quantity guidelines (8-15 per video, 20-45 per interview) | detail without padding | may cap very dense videos |
| Eight types (advice, criterion, question, example…) | to serve advice and interviews | |
| Quote checked word for word by script | to avoid invented quotes | |
| Ads and calls to subscribe ignored | not takeaways | |
| The skill itself is not created | the user only asks for the base | |
| Pilot of 3 videos, then 19 batches launched before the supervisor's first pass | the reminder about /verification came after | checkpoints 1 to 3 checked late |

## 5. Lasting preferences

- Answers in French, simple and concise. Full file paths.
- Decide the details alone and report them at the end. Say what is not done.
- Change neither the idea nor the goal.
