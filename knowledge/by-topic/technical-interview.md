# Technical interview

Coding, system design, technical preparation, LeetCode.

Subtopics, with their number of entries and the line where they start:

- What interviews are for, and their limits (12 entries, line 17)
- What is evaluated, depending on the target level (13 entries, line 145)
- Planning and pacing your preparation (11 entries, line 281)
- Practicing under real conditions and keeping your skills warm (9 entries, line 395)
- Preparing for coding: which problems and how (15 entries, line 491)
- How to behave during the interview (11 entries, line 639)
- System design: what is judged and how to prepare (16 entries, line 753)
- Digging into the candidate's past work (Casey Muratori's drill down) (8 entries, line 919)
- AI in interviews and cheating (9 entries, line 1003)

## What interviews are for, and their limits

### Interviews are there to avoid bad hires, not to test the job

*Steve Huynh · criterion*

Unable to give real work to do in one hour, companies use substitute questions (proxies) and optimize for the fewest false positives: they prefer to turn away people who would have succeeded rather than risk a bad hire. The skills to succeed at work differ from those to succeed in the interview. Don't take it personally: prepare for reality as it is and play the game as it is.

> the purpose is to ensure that companies never hire a bad candidate even if that means filtering out people who would otherwise perform well

> the purpose is to ensure that companies never hire a bad candidate even if that means filtering out people who would otherwise perform well

Sources: [I Did 850 Tech Interviews For Amazon And I Learned This, 3:50](https://www.youtube.com/watch?v=Sb0p1-TGjmc&t=230s); [I Conducted 850 Tech Interviews For Amazon And This Is What I Learned, 3:59](https://www.youtube.com/watch?v=Xq0Fo0W4ttQ&t=239s)

### Interview skills are not job skills

*Steve Huynh · opinion*

The front door doesn't look like the club: LeetCode questions are for getting in but no longer once you're in the job, where you have to prove your worth differently (NeetCode confirms they are not useful at work). Passing interview questions doesn't make you a better engineer: daily work takes far more than an hour, whereas interviews ask for complicated problems, with a key trick or insight, that can be solved quickly. Steve almost never used recursion and dynamic programming professionally, and reversing a linked list or a binary tree has nothing to do with everyday work. Neither does the system design interview: you don't design the Twitter feed in 30 minutes with a stranger, it takes much more effort, detail and coordination.

> the clubhouse does not resemble the gate house.

> turns out that getting good at interview programming questions doesn't make you a better software engineer

> Does not resemble system design in the slightest.

Sources: [How NeetCode Turned Two Months of Hell at Amazon Into a Million-Dollar Business, 20:01](https://www.youtube.com/watch?v=LLUldqkvS6g&t=1201s); [I Try To Forget Everything And So Should You, 5:28](https://www.youtube.com/watch?v=UAzQZdttdsA&t=328s); [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 31:32](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=1892s)

### Interviews rely on proxies that are hard to imitate

*Steve Huynh · criterion*

For lack of time to assess real design and leadership, proxies are used: algorithms prove you can code; stories of large systems built and teams led prove design and leadership.

> these proxy should be very difficult to imitate

Source: [Most Tech Interview Prep is GARBAGE. (From a Principal Engineer at Amazon), 3:17](https://www.youtube.com/watch?v=0Z9RW_hhUT4&t=197s)

### Coding interviews mostly select for raw intelligence and tenacity

*Stefan Mai · criterion*

Few LeetCode questions are useful at work, but they filter for two things: raw intelligence and the willingness to work hard toward a goal. Stefan thinks the coding, design, behavioral combination is reaching the end of the line.

> it's basically selecting on two things like raw intelligence

Source: [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 1:03:01](https://www.youtube.com/watch?v=58mpmDJkFI8&t=3781s)

### The tech interview makes many mistakes without being completely broken

*Stefan Mai · opinion*

Companies keep growing and competing with it; many flaws will persist. Criticisms like "I'll never use this at work" are wrong about the purpose of the interview.

> The tech process makes tons of mistakes. Yes.

Source: [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 1:01:21](https://www.youtube.com/watch?v=58mpmDJkFI8&t=3681s)

### The tech interview process isn't ideal but it's a rational trade-off that scales

*Michael Novati · opinion*

Big companies have tuned it to get precise, not perfect, results, and then performance reviews correct hiring mistakes. One-week contract trials (Stripe in the early days) didn't scale and posed legal problems. Facebook cut intern coding interviews from two to one: similar results, 500 engineer hours saved for 500 interns.

> The interview process is like a rational process, especially at the big companies that has been fine-tuned over time

Source: [How Engineers Break Into The Top 1% | Michael Novati, 39:50](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=2390s)

### At Amazon, going from two phone screens to one changed nothing in the results

*Steve Huynh · anecdote*

The results were indistinguishable, but the second one doubled the work and eliminated people who would have succeeded, shrinking the pool.

> we moved it down to one

Source: [How Engineers Break Into The Top 1% | Michael Novati, 40:55](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=2455s)

### The best interviewers choose about 30% better, the worst do worse than chance

*Steve Huynh · figure*

Steve reports the words of a Bar Raiser who trained him: the best interviewers are better by about 30%, but still let through people they shouldn't and reject good ones. The worst do less well than a coin toss. According to Steve, neither Amazon, nor Google, nor Meta has solved the hiring problem.

> And then they said that the worst interviewers were worse than random chance.

Source: [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 27:45](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=1665s)

### An interview measures programming skill, not future productivity

*Casey Muratori · opinion*

Muratori thinks he can always determine whether someone knows how to program, but no interview tells whether they will be productive at your company. You can see whether they were in the past, not whether they will stay so. He considers this second half possibly unsolvable.

> I think that I can always do an interview that can tell whether someone knows a lot about programming. I do not think there is any way to tell whether they will be productive.

Source: [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 28:49](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=1729s)

### You sometimes get an untrained interviewer: it's not the norm

*Michael Novati · advice*

Candidates coached on approach and communication come back saying their interviewer had been out of school for two years. It happens and skews the game, but it's not the typical case. As he understands it, Meta is trying to rely more on its most senior engineers for interviews.

> you do get like the untrained interviewer sometimes, too. That throws a wrench in it.

Source: [How Engineers Break Into The Top 1% | Michael Novati, 47:02](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=2822s)

### Steve trained thousands of interviewers at Amazon, without that being enough

*Steve Huynh · anecdote*

Steve ran 3 to 4 hour sessions to train people in technical interviewing, but they didn't make good interviewers. Hiring at scale required it.

> I trained thousands of interviewers on how to conduct technical interviews. It's not adequate.

Source: [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 59:09](https://www.youtube.com/watch?v=58mpmDJkFI8&t=3549s)

### Even after nearly a thousand interviews, Steve has sometimes asked a question without knowing the optimal answer

*Steve Huynh · anecdote*

He tries to correct himself and would like a registry of questions where the interviewer would have to prove they can solve them before asking them.

> I've done nearly a thousand interviews and every once in a while I'll, you know, I'll ask a question that I don't know the optimal answer to.

Source: [How NeetCode Turned Two Months of Hell at Amazon Into a Million-Dollar Business, 20:35](https://www.youtube.com/watch?v=LLUldqkvS6g&t=1235s)

## What is evaluated, depending on the target level

### You can get an offer with big hints, and be rejected while knowing the optimal answers

*Steve Huynh · criterion*

He conducted nearly a thousand technical interviews at Amazon. Each question (coding, system design for the more senior, behavioral) has a surface level and a "question behind the question," which is what is actually being evaluated.

> it's possible to get an offer even though you needed big hints to clear the coding and system design questions?

Source: [The Best Interview Advice You Never Got (from ex-Amazon Principal Engineer), 1:04](https://www.youtube.com/watch?v=l7JHKa_Qocw&t=64s)

### Most interview advice is aimed at beginners

*Steve Huynh · opinion*

The obsession with algorithms is justified for a graduate or someone coming out of a bootcamp, not for aiming at senior, principal or staff. Steve mentions more than 800 technical interviews conducted.

> it's all geared toward junior and entry level positions

Source: [Most Tech Interview Prep is GARBAGE. (From a Principal Engineer at Amazon), 0:36](https://www.youtube.com/watch?v=0Z9RW_hhUT4&t=36s)

### For senior and above, coding is necessary but not sufficient

*Steve Huynh · criterion*

The interview has three levels to clear: coding, system design, leadership. They look for leaders able to contribute to large multi-year projects. Endlessly repeating level 1 is a waste of time.

> if you're interviewing for a senior principal role coding is necessary but not sufficient

Source: [Most Tech Interview Prep is GARBAGE. (From a Principal Engineer at Amazon), 3:49](https://www.youtube.com/watch?v=0Z9RW_hhUT4&t=229s)

### Split your preparation according to the target level

*Steve Huynh · method*

Coming out of school or a bootcamp: 90% coding, 10% behavioral. Little experience: 75 / 25. Experienced but below senior: 40 coding, 20 design, 40 behavioral. Coding should not be neglected.

> recommend prepping 90 coding and 10 behavioral questions if you're coming straight out of school or a boot camp

Source: [Most Tech Interview Prep is GARBAGE. (From a Principal Engineer at Amazon), 10:30](https://www.youtube.com/watch?v=0Z9RW_hhUT4&t=630s)

### Senior: 30/30/40; principal: 20/40/40

*Steve Huynh · method*

Senior: 30% coding, 30% design, 40% leadership. Principal: 20% coding, 40% design, 40% leadership. Once coding is judged sufficient, everything focuses on the actual level of seniority.

> for senior engineers the percentage i recommend is 30 code 30 design and forty percent leadership

Source: [Most Tech Interview Prep is GARBAGE. (From a Principal Engineer at Amazon), 11:04](https://www.youtube.com/watch?v=0Z9RW_hhUT4&t=664s)

### The four evaluation dimensions at senior level

*Steve Huynh · criterion*

Quality of what you build (craft), judgment (making the right decisions), problem solving (overcoming difficult obstacles) and communication (reporting on what you did). Each is scored: lowers the bar, meets it or raises it, then comes the offer decision.

> craft, which is the quality of what it builds, judgment, which is whether it makes the right calls or not, problem solving

Source: [Can Devin Actually Do Senior-Engineer-Level Work?, 1:05](https://www.youtube.com/watch?v=XLTM3HCzg0o&t=65s)

### What raises the bar on judgment: not sacrificing security for speed

*Steve Huynh · criterion*

Devin did the extra work that security requires, where the typical engineer at least considers cutting corners on best practices. It also presented the decisions with enough context, without over-engineering, Steve's big fear with agents.

> the typical engineer will at least entertain moving a bit faster by trading away best practices.

Source: [Can Devin Actually Do Senior-Engineer-Level Work?, 6:38](https://www.youtube.com/watch?v=XLTM3HCzg0o&t=398s)

### Raising the bar on problem solving requires a truly ambiguous problem

*Steve Huynh · criterion*

Devin fixed everything it was given, but all the problems had a known shape. It only gets "meets the bar" for lack of proof on an ambiguous problem.

> that it solved a truly ambiguous problem

Source: [Can Devin Actually Do Senior-Engineer-Level Work?, 7:44](https://www.youtube.com/watch?v=XLTM3HCzg0o&t=464s)

### The coding interview evaluates the problem-solving approach and code organization, not the final answer

*Michael Novati · criterion*

The format aims to neutralize frameworks and languages in order to compare candidates with different backgrounds. The calibrated interviewer looks at how you think about a simplified problem and whether you organize the code cleanly. There is no secret list of questions that would exempt you from this.

> It's the thinking process of how you think about code and how you write code.

Source: [How Engineers Break Into The Top 1% | Michael Novati, 43:07](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=2587s)

### A calibrated interviewer adds twists to probe senior judgment

*Michael Novati · criterion, question*

Novati starts from a problem (for example on trees) and adds variations to see your real ease and above all to evaluate what is between the lines: how you reason, top-down or block by block. In system design, he looks at whether you identify the boundaries between the components (the boxes) and know how to re-cut and reconnect them like Lego.

> can they identify the boundaries between boxes and reconnect them and reconfigure them like Legos?

> you're really like kind of testing for between the lines

Sources: [How Engineers Break Into The Top 1% | Michael Novati, 45:21](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=2721s); [How Engineers Break Into The Top 1% | Michael Novati, 45:21](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=2721s)

### A good interviewer tests your agility when the constraints change

*Steve Huynh · criterion*

Steve tried to see whether the candidate can shift their reasoning when the problem moves a bit. This style doesn't scale: when you have to hire thousands of developers, many interviewers are poorly trained, and some are waiting for only one answer.

> Can you do the mental gymnastics that are necessary as constraints change as the problem slightly shifts?

Source: [How Engineers Break Into The Top 1% | Michael Novati, 45:54](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=2754s)

### The live interview also serves to check that you're hiring the right person

*Stefan Mai · criterion*

Faced with the risks of cheating and of prepared questions leaking, the interview is a verification: abilities are judged by watching the person work, which doesn't come down to the result.

> is a way to to sense and kind of a subjective assessment that you can make on someone's capabilities based on watching them work.

Source: [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 8:52](https://www.youtube.com/watch?v=58mpmDJkFI8&t=532s)

### Teaching the interviewer something makes an interview exceptional

*Steve Huynh; Steve Huynh (name inferred) · criterion, advice*

What takes an interview from good to exceptional is teaching the interviewer something about a subject they nonetheless know well. Example: a candidate for the system engineer role (system development engineer) had answered all the coding questions, then taught Steve a lot about systems; he was hired and progressed very fast. Same thing for the YouTube lead role that Steve is hiring for; it is easy and not very telling if the recruiter doesn't know the field (sales for Steve).

> The thing that turns a good interview performance into an exceptional one is when you're able to teach the person that's interviewing you about a subject that they know deeply.

> The thing that turns a good interview performance into an exceptional one is when you're able to teach the person that's interviewing you

Sources: [I Coached a Ex-Microsoft Manager for His Netflix Interview, 26:28](https://www.youtube.com/watch?v=oNxRxSE_eog&t=1588s); ["Delivery Is the Currency of Trust" - How to Answer Mistake Questions, 0:00](https://www.youtube.com/watch?v=v84Hqh6y1Zs&t=0s)

## Planning and pacing your preparation

### Preparing for interviews while employed is an extra full-time job

*Steve Huynh · opinion*

You have to cover coding (Blind 75, Grind 75, NeetCode 150, thousands of problems), system design from senior on and behavioral questions, without knowing when you're ready. Hence the need to choose.

> preparing for interviews while you have a job is a full-time job on its

Source: [How To Prep For Tech Interviews While Working Full-Time, 0:32](https://www.youtube.com/watch?v=-LBUjaNEHcs&t=32s)

### Wanting to be exhaustive leads to bottomless pits in breadth and depth

*Steve Huynh · opinion*

In breadth (ML, AI, Rust, frameworks, embedded) as in depth (you go from Dijkstra back up to philosophy), there is no natural limit.

> you're battling two things that can turn into rat holes breadth and depth

Source: [How To Prep For Tech Interviews While Working Full-Time, 2:44](https://www.youtube.com/watch?v=-LBUjaNEHcs&t=164s)

### Prepare by targeting your weaknesses and deciding what you won't prepare

*Steve Huynh · advice*

Like touching up marker stains instead of repainting the whole house: don't read Designing Data-Intensive Applications cover to cover or do LeetCode in numerical order. Time is the scarce resource.

> you need to be intentional about the things that you won't be preparing for just as much as the things that you need to prepare for

Source: [How To Prep For Tech Interviews While Working Full-Time, 2:12](https://www.youtube.com/watch?v=-LBUjaNEHcs&t=132s)

### Spend 5 to 10% of preparation time on planning

*Steve Huynh · method*

For 3 months (about 90 days), about 5 days to pin down priorities, break things into small pieces, set milestones and anticipate calendar conflicts. He would bet more on a candidate organized backwards than on one who only works on their weaknesses.

> I think it makes a ton of sense to spend a minimum of 5% and optimally 10% of your allotted time to prepare for interviews to dedicate towards planning

Source: [How To Prep For Tech Interviews While Working Full-Time, 9:52](https://www.youtube.com/watch?v=-LBUjaNEHcs&t=592s)

### Plan backwards from the interview date to peak on the right day

*Steve Huynh · method*

Like a fighter before the weigh-in: circle the target date on a calendar and work back to today, a common practice at Amazon. Planning left to right (biggest weakness first) doesn't guarantee that everything will be ready at the same time and ends in cramming.

> working backwards from the date is is a very common Amazon practice and something that I highly recommend that you lean into

Source: [How To Prep For Tech Interviews While Working Full-Time, 8:47](https://www.youtube.com/watch?v=-LBUjaNEHcs&t=527s)

### Let interview prep dictate the fundamentals to study

*Steve Huynh · method*

Start LeetCode directly; when a problem blocks you (for example comparing the complexity of two solutions, or consistency in system design), study precisely that point. Wanting to learn everything first takes years. This is better than reading DDIA from one end to the other.

> let the interview prep tell you what concepts you need to study

Source: [How To Find A Tech Job In An Impossible Market (ex-Amazon Principal Engineer), 9:24](https://www.youtube.com/watch?v=557a30Ss_44&t=564s)

### Algorithms and data structures: a hiring filter to prepare for without making it the whole job

*Steve Huynh · advice*

Many companies use them for the best-paid positions, in live coding. It's mostly book knowledge with excellent videos for learning to solve quickly; don't over-invest.

> don't over index on this stuff just because it's required to get a job

Source: [How I Would Learn To Code (If I Could Start Over), 6:35](https://www.youtube.com/watch?v=_LsreBQ4NF8&t=395s)

### Form a study group with mock interviews

*Uncertain; Maddy Zhang · method, advice*

Preparing while employed is a giant task: splitting it into subtasks makes it realistic. Surround yourself with friends or coworkers who are also looking for a job, organize study sessions and give each other mock interviews. A commitment to someone forces you to keep your goals and makes preparation less lonely.

> we would give each other mock interviews and that really helped maintain accountabilities. (Uncertain)

> if I said said to a friend, I'm going to solve this and we're going to talk about it and I don't solve it, then I feel bad. (Maddy Zhang)

Sources: [How to Interview While Still Employed, 0:00](https://www.youtube.com/watch?v=3yaCq3HP5X0&t=0s); [Why Even Google Engineers Are Relearning Everything | Maddy Zhang, 23:39](https://www.youtube.com/watch?v=7FKNmNYAP-4&t=1419s)

### How Steve went from support to developer: study, internal wiki, mock interviews

*Steve Huynh · method*

With no LeetCode at the time, he looked for coding problems everywhere, solved them on the whiteboard and in an IDE for hours, searched Amazon's internal wiki to learn the types of questions and forced his developer friends to give him mock interviews. Result in 2007: three internal applications, three offers.

> I forced my SD friends to give me mock interviews I interviewed for three developer roles internally at Amazon and got offers for all three

Source: [How Much I Made at Amazon in 18 Years (As a Principal Engineer), 5:31](https://www.youtube.com/watch?v=3gk93625r-o&t=331s)

### A team in turmoil turned a meeting into system design review

*Steve Huynh · anecdote*

A friend of Steve's had scheduled a sync with his working group that was actually used to study system design together; his manager was invited but never came, otherwise he would have seen the interview preparation on the screen.

> he scheduled a sync with his working group that ended up just being them

Source: [Why Even Google Engineers Are Relearning Everything | Maddy Zhang, 24:44](https://www.youtube.com/watch?v=7FKNmNYAP-4&t=1484s)

### Jumping in without preparation cost John dearly

*John · anecdote*

John did 12 to 15 interviews in almost a year. Sure he would quickly find a job again, he started right away, including Amazon first, where he got "crucified": too little prepared in system design and class design (the Amazon locker). He couldn't get over that failure, even on the management questions where he thought he was strong.

> I definitely wasn't interview ready.

Source: [I Coached a Ex-Microsoft Manager for His Netflix Interview, 22:04](https://www.youtube.com/watch?v=oNxRxSE_eog&t=1324s)

## Practicing under real conditions and keeping your skills warm

### Do real interviews rather than grinding through LeetCode alone

*Num · advice*

Instead of aiming for a number of problems solved in isolation, do real interviews. There you learn to manage stress, pick up the interviewer's hints and explain your reasoning; interviewing is a skill you can only master by practicing it.

> interviewing is a skill you can only Master by doing more interviews

Source: [The Best Tech Career Advice For 2025 (From 15 Tech YouTubers), 4:25](https://www.youtube.com/watch?v=hQPrILnHlpQ&t=265s)

### Do interviews at second-tier companies and mocks before your targets

*Steve Huynh · method*

The best way to know whether you're ready is to do real interviews: schedule "tier 2" companies before the main event, and mocks a few weeks before, when you're already in shape so as not to waste them.

> I think that the best way to know whether you're ready to interview is by actually doing interviews

Source: [How To Prep For Tech Interviews While Working Full-Time, 8:47](https://www.youtube.com/watch?v=-LBUjaNEHcs&t=527s)

### Expose yourself to stress in stages before the real interview

*Steve Huynh · method*

First film yourself alone and force yourself to watch the video, then mock interviews with friends or coworkers, then paid mocks. The nervousness never goes away, but you shouldn't be discovering it on the day of the interview.

> You don't want to process high anxiety for the first time during the interview.

Source: [The Best Interview Advice You Never Got (from ex-Amazon Principal Engineer), 6:37](https://www.youtube.com/watch?v=l7JHKa_Qocw&t=397s)

### Review a little every day to exploit the forgetting curve

*Steve Huynh · method*

According to the Ebbinghaus curve, relearning what you have already learned costs far less than starting from zero, and is retained longer the more you review it. Set aside time every day to review what you should already know: a few random LeetCode exercises, and about one mock interview a month with friends who are job hunting. According to Steve, this maintenance of acquired knowledge costs 5 to 10% of the initial learning time.

> it's important to set time away every day to review things that you should already know

> schedule a mock interview every month or so with some friends that are also unemployed

Sources: [Avoid Interview Atrophy At All Costs, 0:39](https://www.youtube.com/watch?v=OKMhTDvvIRw&t=39s); [If I Were Looking For A Tech Job In 2025 I'd Do This, 8:43](https://www.youtube.com/watch?v=fOnUAAUXC1E&t=523s)

### Don't let your interview skills get rusty, by conducting interviews

*Steve Huynh · advice*

Steve has done 850 technical interviews at Amazon, trained thousands of engineers and is a bar raiser. An interview costs about 2 h to 2 h 30 (questions, interview, write-up, debrief), but it's leverage because it maintains other rare skills.

> I've done 850 technical interviews at Amazon I've taught thousands of Engineers how to conduct technical interviews

Source: [3 High-Leverage Career Skills (From a Principal At Amazon), 5:30](https://www.youtube.com/watch?v=wc9gBBybgLw&t=330s)

### Conducting interviews doesn't prepare you to take them

*Steve Huynh · advice*

It helps a bit (listening), but not preparing means watching yourself fail live. Once you're comfortable, doing interviews periodically is enough; more than 100 a year, like Steve some years, becomes a burden and is no longer leverage.

> if you don't prepare for interviews properly you'll actively understand that you are tanking an interview

Source: [3 High-Leverage Career Skills (From a Principal At Amazon), 9:18](https://www.youtube.com/watch?v=wc9gBBybgLw&t=558s)

### Doing LeetCode every morning without looking for a job was a mistake

*Steve Huynh · anecdote*

As an interviewer (more than 850 technical interviews), he wanted to ask questions he had fully mastered, give good hints and keep up with what other companies were asking; so he solved problems every morning. It became a chore that drained his resources for nothing. A bit of prep on a few questions when an interview was coming up would have been enough.

> really all I needed was to do a bit of prep on a couple of questions when an interview was coming up

Source: [I Try To Forget Everything And So Should You, 6:01](https://www.youtube.com/watch?v=UAzQZdttdsA&t=361s)

### A highly qualified candidate failed his whole loop for lack of preparation

*Steve Huynh · anecdote*

Steve expected an easy interview: a referred candidate, coming from a respected company, same level and same tech stack. The person had left a big, shaky codebase to take a 6-month breather and travel. He clearly knew how to code but had not prepared anything, which showed in all the interviews: he failed completely. At Amazon, every SDE has to demonstrate that they can code. You have to keep your interview skills warm even without callbacks, because there are two phases: getting the interview and passing it.

> it was clear to me that this person knew had to code but he didn't spend any time preparing for the interview

> you have to keep your interviewing skills warm

Sources: [Avoid Interview Atrophy At All Costs, 0:00](https://www.youtube.com/watch?v=OKMhTDvvIRw&t=0s); [If I Were Looking For A Tech Job In 2025 I'd Do This, 8:11](https://www.youtube.com/watch?v=fOnUAAUXC1E&t=491s)

### Steve failed an internal interview for lack of preparation

*Steve Huynh · anecdote*

Ten years ago, as a very self-confident senior developer and freshly minted bar raiser, he wanted to change teams and didn't prepare for his interview with a senior principal, who has since become a distinguished engineer. He failed badly and knew it during the interview.

> just because you go to the gym regularly doesn't make you prepared for a bodybuilding competition

Source: [3 High-Leverage Career Skills (From a Principal At Amazon), 9:51](https://www.youtube.com/watch?v=wc9gBBybgLw&t=591s)

## Preparing for coding: which problems and how

### Prepare for coding with a structured list and start right away

*Steve Huynh · method*

For a beginner: take a problem set like Grind 75 or NeetCode 75, note the number of attempts and the date last solved, and do a bit every day. Don't wait until you've finished an algorithms course or book to start: the later you start, the longer the preparation gets.

> track the number of times that you've attempted the problem and the last time that you solved it

Source: [How To Prep For An Interview (From an ex-Principal Engineer), 0:00](https://www.youtube.com/watch?v=Iuni7rj6OlQ&t=0s)

### Start: volume matters, but it plateaus

*Steve Huynh · advice*

The total number of problems solved matters, with a clear ceiling: no point going over 500. The important thing is to get started if you're at zero; the median is already reached around 300 problems.

> the total number of problems you solve matters but there's a clear ceiling so don't go over 500

Source: [I Found The HARDEST LeetCode Question (79% FAILURE RATE), 1:39](https://www.youtube.com/watch?v=0XUzt0D3xMw&t=99s)

### Understand deeply rather than racking up hundreds of problems

*Steve Huynh · advice*

You don't need to solve all of LeetCode; aim for a deep understanding of problems rather than a race for numbers. And none of this is any use if you don't get callbacks or interviews.

> focus on understanding problems deeply rather than racing through hundreds of them

Source: [I Found The HARDEST LeetCode Question (79% FAILURE RATE), 17:17](https://www.youtube.com/watch?v=0XUzt0D3xMw&t=1037s)

### Prepare for coding: concepts and patterns rather than blind LeetCode

*Steve Huynh · method*

Master the fundamental concepts and recognize the patterns. During the interview, thinking out loud, saying what you know and welcoming hints lets you synthesize the solution on the spot.

> receptive to hints is the critical skill that you want to focus on.

Source: [The Best Interview Advice You Never Got (from ex-Amazon Principal Engineer), 3:16](https://www.youtube.com/watch?v=l7JHKa_Qocw&t=196s)

### LeetCode questions rest on patterns you have to learn before you can play

*NeetCode · advice*

Without knowing the applicable pattern, you fail, even if a bit of creativity sometimes helps. So you first have to learn all the patterns. He acknowledges that it's not necessarily the best way to hire.

> if you don't know the pattern, well then you're not going to do well at it.

Source: [How NeetCode Turned Two Months of Hell at Amazon Into a Million-Dollar Business, 18:56](https://www.youtube.com/watch?v=LLUldqkvS6g&t=1136s)

### Mix difficulties and really understand the solutions

*Maddy Zhang · method*

Do a mix of easy, medium and hard. When stuck, don't just look at the answer: read it, understand it, retype it and run it. Otherwise a variant of the same problem blocks you again, as happened to her.

> if you get stuck, don't just look at the answer. Actually read the answer, understand it, type it out yourself and run it

Source: [Why Even Google Engineers Are Relearning Everything | Maddy Zhang, 21:26](https://www.youtube.com/watch?v=7FKNmNYAP-4&t=1286s)

### Keep doing LeetCode

*Maddy Zhang · advice*

It's a necessary evil. Some companies like Meta are testing interviews with an AI assistant; for those, she advises practicing coding with LLMs, without being able to say much about it.

> definitely still grind le code. I know no one really likes it, but it's a necessary evil.

Source: [Why Even Google Engineers Are Relearning Everything | Maddy Zhang, 20:52](https://www.youtube.com/watch?v=7FKNmNYAP-4&t=1252s)

### Engineers at FAANG have worked more on hard problems

*Steve Huynh · figure*

Steve cites a study by interviewing.io: those who focused on hard problems were much more often at FAANG than those who had solved hundreds of medium ones. This is true even though companies mostly ask easy and medium ones. The study crosses more than 100,000 technical interviews with the LeetCode and LinkedIn profiles of more than 700 people.

> Engineers who focused on hard problems were much more likely to work at Fang companies than those who solved hundreds of medium ones

Source: [I Found The HARDEST LeetCode Question (79% FAILURE RATE), 0:32](https://www.youtube.com/watch?v=0XUzt0D3xMw&t=32s)

### 135 hard problems out of 210 are worth 690 mostly medium problems

*Steve Huynh · figure*

A hypothetical example drawn from the data: Alex solved 690 problems including 630 medium, Cara 210 including 135 hard, and they would have about the same interview performance. Hard problems force you to combine several techniques (dynamic programming with sliding window, tree traversal with prefix sums), whereas the others often test a single idea. Difficulty matters much more than number.

> according to the data these two would likely perform exactly the same in their interviews

Source: [I Found The HARDEST LeetCode Question (79% FAILURE RATE), 2:46](https://www.youtube.com/watch?v=0XUzt0D3xMw&t=166s)

### Choose your hard problems by three criteria

*Steve Huynh · method*

Take problems with a decent acceptance rate (so they're doable), that come up often in real interviews, and that allow several approaches so you can tackle them from different angles. Those that rest on a specific trick pay off little.

> have multiple valid solution approaches so you can tackle

Source: [I Found The HARDEST LeetCode Question (79% FAILURE RATE), 3:54](https://www.youtube.com/watch?v=0XUzt0D3xMw&t=234s)

### Programming contests are only useful if you enjoy them

*Steve Huynh · advice*

No correlation was found between contest performance and hiring at top companies. Contests optimize for speed and the perfect solution under pressure; your time is better used elsewhere to prepare for an interview.

> there was no correlation between contest performance and getting jobs at top tech companies

Source: [I Found The HARDEST LeetCode Question (79% FAILURE RATE), 3:20](https://www.youtube.com/watch?v=0XUzt0D3xMw&t=200s)

### A short list of "Swiss army knife" problems to prepare

*Steve Huynh · method*

After Longest Increasing Path: Trapping Rain Water (two pointers, dynamic programming, stack), The Skyline Problem (divide and conquer, BIT, heap), Word Break II (from dynamic programming to tries) and Smallest Range Covering Elements from K Lists (sliding window and heap). Each one works several tools useful in interviews.

Source: [I Found The HARDEST LeetCode Question (79% FAILURE RATE), 12:18](https://www.youtube.com/watch?v=0XUzt0D3xMw&t=738s)

### The most accessible hard: Reverse Nodes in k-Group

*Steve Huynh · example*

It's about reversing a linked list in groups of k. Whoever can reverse a simple list (a classic easy) has done 80% of the way; what remains is to reverse only k nodes at a time and keep the links between groups. Amazon, Meta and Google like it because it tests adapting a basic skill to a slightly more complex case, as in daily work.

> if you can reverse a simple link list a classic easy problem you're 80% of the way there

Source: [I Found The HARDEST LeetCode Question (79% FAILURE RATE), 7:16](https://www.youtube.com/watch?v=0XUzt0D3xMw&t=436s)

### The highest-payoff problem to prepare: Longest Increasing Path in a Matrix

*Steve Huynh · example*

You look for the longest strictly increasing path in a grid. You first think DFS, then you see that you need dynamic programming, and that it's a graph in disguise (topological sort possible). It combines eight concepts, has a 54% acceptance rate and was asked by Amazon, Meta and Google in the last 6 months.

> you need dynamic programming because you're solving the same sub problems repeatedly

Source: [I Found The HARDEST LeetCode Question (79% FAILURE RATE), 11:44](https://www.youtube.com/watch?v=0XUzt0D3xMw&t=704s)

### The most formidable hard actually asked: partition an array to minimize the difference

*Steve Huynh · example*

You have to split an even-sized array into two equal halves whose sums differ as little as possible; brute force is impractical and you have to combine binary search, dynamic programming and bit manipulation. Acceptance rate of 21%, asked by Google, Meta and Amazon. Next come Regular Expression Matching, Reverse Pairs, Median of Two Sorted Arrays and Max Points on a Line.

Source: [I Found The HARDEST LeetCode Question (79% FAILURE RATE), 14:01](https://www.youtube.com/watch?v=0XUzt0D3xMw&t=841s)

## How to behave during the interview

### In interviews, communication and approach matter more than speed

*Steve Huynh · criterion*

A very good interview can start with 15 minutes of thinking and discussing the approach before writing a single line, which would be a disaster in a contest. Communication and the way you solve the problem weigh far more than raw coding speed.

> in an interview communication and problem solving approaches matter much more than raw coding speed

Source: [I Found The HARDEST LeetCode Question (79% FAILURE RATE), 3:54](https://www.youtube.com/watch?v=0XUzt0D3xMw&t=234s)

### Coding: the real question is "is this person a good problem solver?"

*Steve Huynh · criterion*

An optimal solution produced in 3 minutes in silence only shows overtraining. It's better to reason out loud, from brute force (sort, n log n) to a linear hash table and then a running calculation without linear memory, even when you know the answer. This lets you succeed without knowing the answer at the start.

> the question behind the question for coding is, is this person a good problem solver?

Source: [The Best Interview Advice You Never Got (from ex-Amazon Principal Engineer), 2:10](https://www.youtube.com/watch?v=l7JHKa_Qocw&t=130s)

### Always think out loud, in all three types of interviews

*Steve Huynh · advice*

It maximizes the chance of getting a decisive little hint in coding, allows a real conversation in system design even on unfamiliar ground, and shows your reasoning in behavioral. Add it explicitly to your preparation.

> If you can think out loud, this maximizes your luck surface area.

Source: [The Best Interview Advice You Never Got (from ex-Amazon Principal Engineer), 17:42](https://www.youtube.com/watch?v=l7JHKa_Qocw&t=1062s)

### Read and follow the recruiter's prep documents

*Steve Huynh · advice*

Recruiters give guides, videos, articles and sometimes the questions themselves (for example, sorting LeetCode by Meta questions from the last 3 months). A client who had skimmed LinkedIn's document discovered that the examples were exactly the questions asked. Don't study at random.

> They are telling you what's going to be in the interview. Listen to them.

Source: [7 Mistakes Every Candidate Makes (From an Amazon Bar Raiser), 3:53](https://www.youtube.com/watch?v=HXFX9yrenzQ&t=233s)

### In system design, listen to the interviewer and let yourself be guided

*Steve Huynh · advice*

The point is not to design a system that would take months: the interviewer wants an interesting conversation on the topics they chose to size you up.

> make sure to listen to what the interviewer is saying and let them guide you through their questioning

Source: [I Conducted 850 Tech Interviews For Amazon And This Is What I Learned, 5:18](https://www.youtube.com/watch?v=Xq0Fo0W4ttQ&t=318s)

### Never say "I've already seen this question"

*Steve Huynh · advice*

It breaks the frame of the interview: either the interviewer expects a perfect answer, or they pick a harder question you haven't prepared. Many famous questions are only the first half, with a constraint or a change of scale planned next. In system design, saying it brings nothing: follow the interviewer's direction.

> You want to be honest and demonstrate that you're a person with integrity.

Source: [7 Mistakes Every Candidate Makes (From an Amazon Bar Raiser), 0:32](https://www.youtube.com/watch?v=HXFX9yrenzQ&t=32s)

### Show your preparation instead of announcing it

*Steve Huynh · example*

On reversing a linked list, say: "I can do it three ways: with a stack, with recursion and an implicit stack, or in place with no extra memory; which one do you want to see?". The interviewer sees that you have mastered it and generally asks for the optimal solution.

> Don't tell them that you've prepared. Show them.

Source: [7 Mistakes Every Candidate Makes (From an Amazon Bar Raiser), 1:38](https://www.youtube.com/watch?v=HXFX9yrenzQ&t=98s)

### Prepare a sharp technical question for "Do you have any questions?"

*Steve Huynh · method*

Find a post or a video from the company related to the targeted organization, say you found it interesting, then ask the most technical person on the panel about a specific aspect, glossed over or sensitive. This signals bias for action, technical understanding and the ability to formulate an impressive question.

> ask a question about a specific aspect of it that you're curious about that was maybe glossed over or maybe is sensitive

Source: [I Coached a Ex-Microsoft Manager for His Netflix Interview, 28:06](https://www.youtube.com/watch?v=oNxRxSE_eog&t=1686s)

### He failed a system design on a system he had built himself

*Steve Huynh · anecdote*

Asked about a system that he had built and in whose field he had filed patents, Steve talked about the reality of putting it into production while the interviewer wanted to go elsewhere, and failed. The interviewer is looking for a conversation on the topics they choose: listen and let yourself be guided.

> I'm trying to have an interesting conversation about some of the topics I want to talk about to size you up

> I bombed that question that I should have crushed

Sources: [I Did 850 Tech Interviews For Amazon And I Learned This, 4:56](https://www.youtube.com/watch?v=Sb0p1-TGjmc&t=296s); [I Conducted 850 Tech Interviews For Amazon And This Is What I Learned, 4:38](https://www.youtube.com/watch?v=Xq0Fo0W4ttQ&t=278s)

### Interviews have surprises: keep a good attitude

*Maddy Zhang · anecdote*

An on-call interviewer interrupted her coding interview for a major incident; she joked that at least she wasn't using their model to cheat, and she passed. Another disappeared after a power outage: after 20 minutes of waiting she wrote to the recruiter and the interview was rescheduled.

> least you know, I'm not using your model to cheat on this interview.

Source: [Why Even Google Engineers Are Relearning Everything | Maddy Zhang, 14:53](https://www.youtube.com/watch?v=7FKNmNYAP-4&t=893s)

### Diagnose by binary search and only one change at a time

*Steve Huynh · method*

The best people on incident calls do a binary search, cutting the search space in two at each iteration. Two simultaneous fixes prevent you from knowing which one worked, or even whether it resolved itself.

> they made one change at a time because if you do two fixes at once and it works, now you don't know which one fixed it

Source: [If You're Worried About Layoffs in 2027, Watch This, 6:42](https://www.youtube.com/watch?v=7jKH8ROESz0&t=402s)

## System design: what is judged and how to prepare

### A system design interview is a design discussion, not the actual design of the system

*Steve Huynh · criterion*

Designing an Instagram, Amazon, Prime Video or Twitter feed that you would put into production is impossible in 30 to 45 minutes (hundreds of people, years of evolution) and there is no right answer. The real question is "could this person contribute to our design?": what is evaluated is the ability to lead a solid and useful discussion about existing systems, the quality of the conversation (active listening, critical thinking, contribution). No credible textbook really covers big-company engineering, beyond books like DDIA. On a disagreement, what is mainly checked is that differences don't turn into a fight. Even in coding, you can pass without finding the optimal solution right away.

> The real right answer is that you convince the other person that you've got the system design chops

> the mental model for me when I was doing all of the system design interviews was can we have a useful conversation

> The underlying question is, do I believe that this person could make a contribution to our systems design?

Sources: [7 Mistakes Every Candidate Makes (From an Amazon Bar Raiser), 11:35](https://www.youtube.com/watch?v=HXFX9yrenzQ&t=695s); [How Engineers Break Into The Top 1% | Michael Novati, 48:10](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=2890s); [The Best Interview Advice You Never Got (from ex-Amazon Principal Engineer), 12:10](https://www.youtube.com/watch?v=l7JHKa_Qocw&t=730s)

### System design questions are behavioral questions in disguise

*Steve Huynh · criterion*

"How would you design the Facebook feed?" probes whether you have already built such systems. The follow-ups come: scaling to millions or billions of users, availability and resilience, latency with worldwide data. Without experience, it shows; you don't learn it like a coding problem.

> system design questions on the surface look like situational questions but in reality they are veiled behavioral

Source: [Most Tech Interview Prep is GARBAGE. (From a Principal Engineer at Amazon), 4:57](https://www.youtube.com/watch?v=0Z9RW_hhUT4&t=297s)

### In system design there is no right answer, only trade-offs

*Stefan Mai · advice*

Many engineers are uncomfortable outside the binary of right or wrong: design is a matter of taste and judgment. Accepting it is the first step. Reading replaces part of experience, but not all of it (a memory leak in production gets internalized differently).

> It's all trade-offs. There is really no optimal and I think that is maybe the first step to learning system design.

Source: [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 52:36](https://www.youtube.com/watch?v=58mpmDJkFI8&t=3156s)

### The system design interview is a diagnostic, not the real work

*Stefan Mai · criterion*

It looks for a signal that correlates with effectiveness: framing requirements, laying out a high-level architecture, diving into parts, weighing trade-offs. The really hard trade-offs take days and benchmarks, which you don't see in 45 minutes.

> a signal that tries to correlate with whether you'd be effective on the job.

Source: [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 56:26](https://www.youtube.com/watch?v=58mpmDJkFI8&t=3386s)

### In system design, trade-offs and reasoning are judged, not just the solution

*Stefan Mai · criterion*

The evaluation isn't only about a solution deemed correct: it's about the trade-offs made along the way and about how the candidate thinks. These judgments remain subjective and hard to structure.

> It's about all the trade-offs that they came in on the way there.

Source: [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 9:24](https://www.youtube.com/watch?v=58mpmDJkFI8&t=564s)

### System design also serves as a subjective test by a senior engineer

*Stefan Mai · criterion*

There is a rubric, but also a large subjective part: a more experienced engineer judges whether the candidate is "good enough." This matters, because hiring people the team doesn't respect makes the organization crack.

> there is a huge subjective factor which is just basically you know someone else saying is this engineer you know

Source: [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 1:03:34](https://www.youtube.com/watch?v=58mpmDJkFI8&t=3814s)

### Beyond senior or early staff, they rely on the project retrospective

*Stefan Mai · criterion*

Classic system design tops out around senior level, or even early staff. For higher levels, you're asked to talk about a system actually built, with the decisions, the approach and the constraints. These interviews require an interviewer competent enough to judge.

> go tell me about a system that you actually built like let's really dive into the decisions that you made

Source: [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 57:30](https://www.youtube.com/watch?v=58mpmDJkFI8&t=3450s)

### A diagram made of AWS icons connected by lines is not a system design

*Steve Huynh · criterion*

Steve says that one of his annoyances with SDE 1s and 2s was getting, as a "system design," AWS building blocks assembled like Legos. What he expects is the design itself, not an assembly of services.

> like all these SD ones and twos coming in is like, here's my system design and it was just like a bunch of AWS icons with lines between them

Source: [A Month of Dev Work in 90 Minutes With Arjay McCandless, 8:54](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=534s)

### How a system design interview unfolds

*Steve Huynh · method*

1) Clarify the need and gather functional and non-functional requirements, without which the interviewer concludes that you build without thinking about the problem. 2) Define the main entities and sensible APIs. 3) Propose a high-level architecture that holds up. 4) Follow the interviewer into the deep dives (scaling, tricky case, extensibility).

> does this person clarify what I mean and gather both functional and non-functional requirements.

Source: [The Best Interview Advice You Never Got (from ex-Amazon Principal Engineer), 12:44](https://www.youtube.com/watch?v=l7JHKa_Qocw&t=764s)

### Design Ticketmaster: how do you guarantee seats side by side?

*Steve Huynh · question*

After entities (customer, ticket, event), search and transaction, he dug into a tricky point: four tickets bought for a concert with assigned seating must be adjacent, how do you model that? He wasn't looking for Amazon's solution (he ran its ticketing offering) but a useful discussion. The worst candidates steered toward a prepared topic or looked for a trap.

> The candidates that did the worst were the ones that tried to steer the conversation away to something that they had prepared for

Source: [The Best Interview Advice You Never Got (from ex-Amazon Principal Engineer), 14:25](https://www.youtube.com/watch?v=l7JHKa_Qocw&t=865s)

### And what if you had 10,000 times more data?

*Christophe Bisciglia · question*

In new grad interviews at Google, after an algorithms exercise, he followed up with 10,000 times more data, where everything would break. The follow-up tests the ability to reason at large scale, which undergraduate studies didn't teach.

> what would you do if you had 10,000 times as much data and just everything would break down

Source: [Should You Leave Big Tech or Ride It Out? | Christophe Bisciglia, 5:36](https://www.youtube.com/watch?v=efC1_kSIGhA&t=336s)

### Prepare for system design by building systems

*Steve Huynh · advice*

Without design experience, you can succeed with a few books and an understanding of existing systems, but the answers stay textbook. The best conversations come from experience: knowing why to make one choice rather than another, sometimes because it blew up in your face. Look in your current job for ways to contribute to design.

> the best way to prepare for a system design interview is to actually build a bunch of systems

Source: [HOW OLD ARE YOU?!, 6:05](https://www.youtube.com/watch?v=MHdPt46R6ec&t=365s)

### Learn system design backwards from the system to build

*Stefan Mai · method*

Rather than starting from building blocks like consistent hashing and hoping to know how to build WhatsApp, start from the need (a large-scale chat system) and ask which intuitions and proven patterns to draw on. Example of a pattern: for a leaderboard, record, aggregate offline, serve from a cache.

> we instead walk backwards from all right we need to build a large scale chat system like what should your intuition be here

Source: [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 54:49](https://www.youtube.com/watch?v=58mpmDJkFI8&t=3289s)

### Expose yourself to paradigms missing from your daily work for system design

*Arjay McCandless · advice*

At Amazon, everything he did was CRUD with API Gateway, Lambda and DynamoDB, without ever touching Kafka and rarely SQS. He also recommends LeetCode and Hello Interview to go in depth.

> Never exposed to things like Kafka.

Source: [A Month of Dev Work in 90 Minutes With Arjay McCandless, 1:18:00](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=4680s)

### System design for mid levels and beyond: two resources

*Maddy Zhang · advice*

She recommends the Hello Interview channel, which shows what passes at mid, senior or staff level, and "Grokking the System Design Interview" for the fundamentals and classic cases.

> they give you, oh, this is passing for a mid-level candidate or for a senior candidate or for a staff candidate.

Source: [Why Even Google Engineers Are Relearning Everything | Maddy Zhang, 21:59](https://www.youtube.com/watch?v=7FKNmNYAP-4&t=1319s)

### How John filled his technical gaps

*John · anecdote*

At Anduril, a class design interview (write a class that transfers a file to the cloud) revealed a weakness. He got help from a peer at Netflix who coaches, then turned to AI engineering (ByteByteGo's AI engineering track, MLOps communities) and started coding and building, which gave him more confidence than LeetCode. He now works with a young startup.

> I just started getting my hands on on code

Source: [I Coached a Ex-Microsoft Manager for His Netflix Interview, 24:15](https://www.youtube.com/watch?v=oNxRxSE_eog&t=1455s)

## Digging into the candidate's past work (Casey Muratori's drill down)

### The "drill down": have the candidate teach their own code, on a subject chosen by the interviewer

*Casey Muratori · method*

A method learned from Chris Hecker: chat, read the resume, pick a piece of the candidate's past work yourself (so that they can't bring their prepared topic, while staying on something they actually did), go down to a literal implementation detail and ask them to teach it to you. A good programmer always manages it, a weak one doesn't, and Muratori says he has never seen it fail. It works better when the interviewer is from the same field and can steer toward what they know.

> you go all the way down to a literal implementation detail and you make them teach you that thing.

> You narrow in on something of your choosing so that they don't really have the ability to pick it.

Sources: [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 29:54](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=1794s); [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 29:54](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=1794s)

### During the drill down, the interviewer plays ignorant without setting traps

*Casey Muratori · method*

He has the candidate teach him things he sometimes already knows: he isn't trying to mislead, but he feeds no answers and lets the candidate do the work. A candidate who is comfortable discussing technical matters with him is the condition for a good interview.

> I do already know. So I don't I I'm acting dumb in this.

Source: [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 32:08](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=1928s)

### Ask about the candidate's work to put them on safe ground, then add constraints

*Casey Muratori · method*

Starting from code the person wrote puts them at ease and gets them reasoning as they do at work, instead of testing them on an exercise they memorized or have never seen. If they don't understand their own code, that is already strong information. Then come the curveballs, for example: and what if it had to be done in 30 milliseconds, or without such and such component?

> If you focus on something the person has done, it's coming from a place of comfort already.

Source: [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 32:41](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=1961s)

### Not understanding code you wrote is a very strong signal

*Casey Muratori · criterion*

A good programmer remembers how they did things, even 30 years later, with a few inaccuracies. If they don't understand their own code, Muratori concludes that they are probably not the right person. Exercises learned by heart, on the other hand, don't help him judge.

> this code that they worked on, that they wrote and they don't understand it, that's already very good information to me

Source: [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 32:41](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=1961s)

### The drill down works better between people from the same field

*Casey Muratori · criterion*

An interviewer from the field knows the typical difficulties and can steer the discussion to check that the candidate knows them. Outside the field, as for him facing a ticketing system, he follows what seems interesting and it still works, less well. In practice you generally hire in your own discipline.

> it still kind of works but it works better if you and and you always presumably would be interviewing someone in the similar

Source: [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 40:55](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=2455s)

### Drill down question: "Which part of this code did you write, and how was it structured?"

*Casey Muratori · question*

After "tell me about code you wrote yourself," he follows up: which back end, which language, which part exactly, how the program was structured, then what type of request comes in and how the client object is obtained. He is trying to see whether the candidate can keep going down into the details indefinitely. The long version would walk through the whole system, for example locking tickets across several machines.

> walk me through kind of like roughly how that was structured this this Java program that that's handling these tickets

Source: [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 36:29](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=2189s)

### Dig down to the hard problem: "the tickets need to be locked across several machines"

*Casey Muratori · question*

The full version of his interview walks through the whole system and pushes toward the difficulty, here locking seats with several servers, by following up again and again. If the candidate keeps answering in depth, they are clearly competent enough for the job; you see it very quickly.

> you have multiple machines and the tickets need to be locked, right?

Source: [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 38:09](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=2289s)

### Example of Steve's answer on a ticketing system: two-step booking and seat fragmentation

*Steve Huynh · example*

On a Ticketmaster clone in Java split into web services, he explains the big on-sales where traffic peaks at the opening and you can't sell a seat twice: a search locks the tickets ("encumber"), the customer has 15 minutes to pay, then the timer puts them back on sale. He adds the problem of unsellable isolated seats, close to malloc memory fragmentation, unsolved in general. The answer is good because it gives the constraints, the mechanism and a specific hard problem.

> You would search and encumber these tickets >> and then you had a lock on them basically.

Source: [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 37:03](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=2223s)

## AI in interviews and cheating

### AI changes almost nothing about a well-done interview preparation

*Michael Novati · advice*

His cofounder presented the same slide on preparing for interviews before and after AI, only the title changed. Mental preparation, communication, thinking and the way of talking about the problem remain identical.

> not not much has actually changed before and after AI if you're preparing properly for interviews.

Source: [How Engineers Break Into The Top 1% | Michael Novati, 44:14](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=2654s)

### Faced with AI cheating: back to the whiteboard or AI allowed with a much higher bar

*Steve Huynh; Steve Huynh (name inferred) · opinion*

Cheating with GPT has become widespread, including in coding interviews. Two possible responses: bring candidates back on site in front of a whiteboard, or explicitly allow AI, raise the bar sharply and evaluate the 5 or 10% that it can't do.

> fly people in for the interview

> They're just going to go back and do what they used to do, which is fly people in for the interview and then give them a whiteboard.

Sources: [How NeetCode Turned Two Months of Hell at Amazon Into a Million-Dollar Business, 30:03](https://www.youtube.com/watch?v=LLUldqkvS6g&t=1803s); [How AI is Reshaping Technical Interviews, 0:00](https://www.youtube.com/watch?v=vjMJjIzowpI&t=0s)

### What an AI coding interview looks like

*Stefan Mai · method*

You are placed in a codebase with several files, more realistic than a Two Sum type problem but smaller than at a company, with an AI chat panel. The interviewer goes through a series of questions (generally 3 or 4 get covered): explore the code, fix bugs, add features, discuss design and scalability. Quality counts, because generated code often works but doesn't hold up over time.

> Candidates usually make it through three or four of these questions.

Source: [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 4:28](https://www.youtube.com/watch?v=58mpmDJkFI8&t=268s)

### With AI, the typical failure is delegating everything without critical examination

*Stefan Mai · criterion*

Interviewers mostly look at results: does the code work, does the candidate understand what's going on. The frequent failure is letting the AI do everything without rereading or understanding. Few companies know how to evaluate prompt quality, their rubrics are more about usage (use, overuse) and outputs.

> they're just, you know, getting the AI to do everything, but they're not critically examining what's going on.

Source: [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 7:13](https://www.youtube.com/watch?v=58mpmDJkFI8&t=433s)

### In these new interviews, memorizing LeetCode patterns weighs less

*Stefan Mai · criterion*

Data structures and algorithms are still there, but there is less expectation of recognizing "sliding window" or "dynamic programming," which AI knows how to do. The emphasis is on building a feature and finding the next step on your own.

> the problems do have data structures and algorithms like data structures and algorithms are still there I think there's less emphasis on kind of memorizing

Source: [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 11:02](https://www.youtube.com/watch?v=58mpmDJkFI8&t=662s)

### AI coding interviews don't have clear criteria yet

*Stefan Mai · criterion*

At Meta, coding interviews with AI are widely deployed, but candidates and interviewers don't really know how to evaluate them. Finishing the problem can depend on a lucky prompt, and some succeed without using AI at all.

> So whether they finished the problem may be related to whether they stumbled into the right prompt.

Source: [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 2:51](https://www.youtube.com/watch?v=58mpmDJkFI8&t=171s)

### Meta is adding an AI-assisted coding interview, with large amounts of starter code

*Michael Novati · advice*

According to Novati, as a partial complement to the classic whiteboard, the candidate gets a coding pad, simple LLMs and a lot of starter code, which they must explore and then extend with features. Meta should calibrate these questions before rolling them out widely. Other companies will probably follow.

> you have access to simple LLMs and much larger amounts of starter code that you likely need an LM to help navigate and then adding features

Source: [How Engineers Break Into The Top 1% | Michael Novati, 49:50](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=2990s)

### The format of AI interviews remains highly variable: find out the type of exercise

*Michael Novati · advice*

A LeetCode-style file with a bit of AI, a few classes of a board game to model or a codebase in which to add a feature give very different experiences. Novati didn't have concrete information yet, except that it will be more practical with more starter code.

> There's a huge spectrum of coding

Source: [How Engineers Break Into The Top 1% | Michael Novati, 53:09](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=3189s)

### "Concretely, how does Meta use AI in interviews?"

*Steve Huynh · question*

Steve asks what form the change takes in practice, then whether it's lasting or a trial that will be abandoned. He reads the novelty as an experiment rather than as an established shift across the whole industry.

Source: [How Engineers Break Into The Top 1% | Michael Novati, 49:16](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=2956s)

