# Verification log

*Translated from French. File names, topic keys and field names are the English ones of this repository. The user's words are translated; the originals are in [alifeengineered_fr](https://github.com/alexandreeberhardt/alifeengineered_fr).*

## 2026-12-24: checkpoints 1 (contract), 2 (plan), 3 (prompts given to the sub-agents)

Verdict: minor gaps (contract compliant; sonnet and medium effort checked in the metadata of the agents launched; batches = 127 videos + 172 Shorts).

| No. | What the user said | What the work does, and where | Severity | Fix |
|---|---|---|---|---|
| 1 | "get the takeaways in a detailed way" | `_work/prompt-extract.md`, "Quantity": "long interview 20 to 45" caps the long videos. Observed: 23 to 41 takeaways for 11,000 to 16,000 words (1 per 300 to 650 words), against 1 per 170 to 260 on short videos. 32 videos of more than 8,000 words carry 63% of the text of the long videos. | to fix | A proportional guideline with no cap (about 1 takeaway per 250 words) and a second pass on the videos under that threshold. |
| 2 | "Include and deduplicate" + "Keep, with the name" | `verification/plan.md`, step 4: the merge keeps the sources, but nothing says it keeps the names (`who`) or the details specific to each version. | detail | The merged entry keeps all the distinct details and the name attached to each source. |

Decisions taken without the user
- 19 fixed topics, a single one per takeaway (contract, section 4).
- Ads and calls to subscribe ignored; the skill is not created (contract, section 4).
- Launch prompts of the Shorts: "Many Shorts are clips from interviews" (unchecked assumption, effect limited to attribution).

What the user would say on reading it
"This is what I asked for, but the big interviews must not be less detailed than the small videos."

## 2026-12-24: checkpoints 4 (results of the extraction) and 3 (sorting prompt)

Verdict: minor gaps overall, but one localized blocker (wrong names in one video). The volume and the detail answer the request (previous gap no. 1 settled: 1 takeaway per 271 to 281 words above 8,000 words). The sample is faithful to the texts. v14 not examined.

| No. | What the user said | What the work does, and where | Severity | Fix |
|---|---|---|---|---|
| 1 | "Keep, with the name" | `jsonl/efC1_kSIGhA.jsonl`: 17 takeaways out of 41 attributed to "Philip Su", who is absent from the transcript. They are the stories of the guest Christophe Bisciglia (3:21, 5:04, 9:31...). | blocker | Replace with "Christophe Bisciglia", rerun `prepare.py`. |
| 2 | "Keep, with the name" | The same people under two names: "Philip" (33) and "Philip Su" (56); "Dimitri" (44, rMi8, uInD, y9as) and "Demetri Spanos" (41, probable, to confirm). | to fix | Unify before sorting (the sorting prompt compares names). |
| 3 | "Include and deduplicate"; "duplicates merged when sorting by topic, keeping the links to all the sources" (answer reported in the contract) | `prompt-sort.md` + `prepare.py`: one agent per topic only sees its own topic. A Short classified elsewhere than its source is never merged (e.g. "Much cheaper software will give rise to brand new formats", entrepreneurship-and-content, and "Like YouTube, AI will create formats we cannot imagine", ai). Out of 184 takeaways from Shorts close to a source passage, 33 have another topic than their neighbors (upper bound). | to fix | Before sorting, with `shorts_source.json`, put the Short's takeaway in the same file as its twin, or do a merging pass across topics. |
| 4 | "doubtful cases marked" (contract, answers) | `prepare.py`: the names inferred for 107 takeaways from Shorts (key `inferred`, inferred within 45 s) do not appear as inferred in `sort/*.txt` nor in the plan. | detail | Flag it in the entries ("name inferred from the source video"). |

Decisions taken without the user
- Speaker names of Shorts inferred from the source video (`prepare.py`).
- Duplicate threshold between a Short and a video: 25% of runs of 6 words in common (`match_shorts.py`).

What the user would say on reading it
"Very good on the detail, but I don't want a guest's words put under another guest's name."
