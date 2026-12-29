# Two Pieces of Code That Nearly Got Me Fired From Amazon (Principal Engineer)

[Watch the video](https://www.youtube.com/watch?v=IwFYaDuiqsk) · 5 takeaways

## At Amazon, five severity levels and a post-mortem (COE) for incidents

*1:04 · Steve Huynh · method · Company culture*

SEV5 is the least serious, SEV4 blocks one person, SEV3 a team, SEV2 requires an on-call to respond within 15 minutes, SEV1 affects the company with a general conference call. SEV1s require a "correction of error" (COE), a valuable mechanism but very uncomfortable when you are the cause.

> Coes are a great mechanism but they're they're very uncomfortable to deal with when it's clear that you're the root cause

## Failure story 1: an unescaped "#" prefix deleted almost all the video files

*5:36 · Steve Huynh · anecdote · Behavioral interview*

On the ingestion team of Unbox (the precursor of Prime Video), his code guessed that a transfer was finished when the size stopped changing, not knowing that the partner software prefixed temporary files with "#". The deletion of old S3 chunks with this unescaped prefix became "delete everything". He stopped the code, S3 (internal to Amazon) restored within a few days, instead of at least a year of asking the studios again; he fixed the filtering and the escaping, and kept his job.

> because I didn't properly escape the character the prefix I provided was Slash which meant that I was deleting everything in the source video bucket

## Failure story 2: an order of more than a billion items blocked all of Amazon's US orders

*9:31 · Steve Huynh · anecdote · Behavioral interview*

For lack of a test environment, a bug bash placed real orders in production and then canceled them. A huge quantity entered by someone on the team reached the tax calculation service, which looped over each item, exhausted the memory, crashed, and picked up the same order again ("poison pill") after each restart.

> this one would prove particularly problematic because it halted all of Amazon's orders in the

## A poison pill order could have been stopped in five places

*11:12 · Steve Huynh · method · Engineering craft*

Input validation (front and back) and quantity limits; a dead letter queue for messages that fail too often; memory limits and circuit breakers with automatic restart; a real test environment; service isolation (partitioning the fleet so that half the orders go through, which also makes it possible to find the culprit by bisection). Each team took its share without blaming.

> we identified at least five different places where this could have been prevented

## Big incidents come from several aligned flaws; the real fault is not learning

*12:50 · Steve Huynh · opinion · Engineering craft*

They rarely have a single person or error as their cause: it is the Swiss cheese model. In a complex system errors are inevitable, and each incident is a chance to make systems, processes and teams more robust, which Amazon's blameless culture allows.

> they're usually the result of multiple small gaps in the system lining up perfectly

