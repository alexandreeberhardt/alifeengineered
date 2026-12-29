# Plan
1. Extraction: 1 pilot + 17 batches of videos + 2 batches of Shorts, one Sonnet medium agent per batch. Output `_work/jsonl/<ID>.jsonl`.
1b. Second pass by the agents on their videos of more than 8,000 words, with no cap (supervisor's gap no. 1).
2. Check by script: 299 videos present, exact quotes, timestamps, valid topics. A sample is proofread.
3. By video: a script generates `by-video/<name>.md`.
4. By topic: a script groups by topic, then Sonnet medium agents order each topic into subtopics and spot the duplicates. A script merges: all the sources are kept, with the name of who is speaking and the details specific to each version; no takeaway disappears without being attached to another one.
5. `index.md`: topics, number of takeaways, short instructions for the skill.
