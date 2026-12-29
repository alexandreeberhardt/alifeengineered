# A Life Engineered: transcripts and knowledge base

Notes drawn from the YouTube channel [A Life Engineered](https://www.youtube.com/@ALifeEngineered) by Steve Huynh, former Principal Engineer at Amazon. A personal, unofficial repository, with no connection to him.

It holds the transcripts of 299 videos and 2810 takeaways drawn from them, sorted into 19 topics (promotion, interviews, negotiation, AI, etc.). The base is built so that an assistant can draw on it to give career advice or run a mock interview. The assistant is not in this repository.

The takeaways were written in French, then translated into English by a model. The French original is in [alifeengineered_fr](https://github.com/alexandreeberhardt/alifeengineered_fr).

## Contents

| Path | Contents |
|---|---|
| [index.md](index.md) | The 329 videos found on the channel, with their links. 299 have a transcript. |
| [transcriptions/](transcriptions/) | 127 videos and 172 Shorts, from 2021-02-13 to 2026-12-21. YouTube's automatic subtitles, with timestamps. |
| [knowledge/index.md](knowledge/index.md) | Entry point of the base: the 19 topics and their subtopics. |
| [knowledge/by-topic/](knowledge/by-topic/) | 2429 entries ordered by topic, then by subtopic. Each entry says who is speaking and links to the second of the video. |
| [knowledge/by-video/](knowledge/by-video/) | The 2810 takeaways, video by video. |
| [knowledge/_work/](knowledge/_work/) | Scripts, prompts given to the agents and intermediate data. |
| [knowledge/verification/](knowledge/verification/) | What was asked for, and the log of the gaps found along the way. |

## How it was made

1. Claude Sonnet agents read each transcript and write the takeaways in French: who is speaking, the topic, the type (advice, method, criterion, question, example, anecdote, opinion, figure), the detail and a quote in English. The prompt is in [knowledge/_work/prompt-extract.md](knowledge/_work/prompt-extract.md).
2. [knowledge/_work/verify.py](knowledge/_work/verify.py) rejects any quote that is not found word for word in the timestamped paragraph of the transcript. 2766 of the 2810 takeaways carry a quote.
3. One agent per topic orders the takeaways into subtopics and merges the duplicates, for example a Short cut from an interview. [knowledge/_work/verify_sort.py](knowledge/_work/verify_sort.py) checks that each takeaway appears exactly once. The 2810 takeaways make 2429 entries.
4. Claude Sonnet agents translate the titles and details into English, with the prompt in [knowledge/_work/translation/prompt.md](knowledge/_work/translation/prompt.md). The quotes are not translated: they are the original English. [knowledge/_work/translation/check.py](knowledge/_work/translation/check.py) compares each translation with its French source: same ids, similar length, no French left, same numbers.
5. [knowledge/_work/render.py](knowledge/_work/render.py) generates the Markdown files. It runs from `knowledge/_work/`.

The prompts of steps 1 and 3 and the documents in `knowledge/verification/` are translations: the agents were given the French versions.

## Limits

- The automatic subtitles contain mistakes and do not say who is speaking. The speaker is inferred by the model. 80 takeaways have no name, and 108 names of Shorts come from the video they were cut from.
- Only the quotes are checked by script against the transcript. The French summaries were written by a model and only a sample was proofread.
- That proofreading found 17 takeaways of one video attributed to the wrong guest. It is fixed, but there may be others.
- The English text is a model's translation of those summaries, so it is two steps away from what was said. The script checks its shape, not its meaning: 13 entries out of 3098 were read against the French.
- `verify.py` requires a detail of at least 70 characters here, against 80 in the French version, because the English runs about 6% shorter.
- 30 videos have no transcript: 28 are for members only, 1 has no subtitles, 1 is unavailable.
- Each takeaway is filed under a single topic, out of 19 set in advance.

## Rights

The videos and what is said in them belong to Steve Huynh and his guests. To ask for a removal, open an issue.
