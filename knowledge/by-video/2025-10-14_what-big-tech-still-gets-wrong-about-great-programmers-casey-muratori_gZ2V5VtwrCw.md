# What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori

[Watch the video](https://www.youtube.com/watch?v=gZ2V5VtwrCw) · 42 takeaways

## He got into Microsoft in high school thanks to someone from his town, instead of going to university

*2:13 · Casey Muratori · anecdote · Learning*

He programmed alone at home, before the mainstream Internet. Someone from his town who had gone to Microsoft, and carried weight there, got him a summer internship even though they didn't take high school students. The people he met there changed his trajectory; he considers it was pure luck and that without it he would simply have gone to university.

> there was no way for me to like manifest that outcome.

## An intern without supervision, he would have needed a firm hand

*3:19 · Casey Muratori · anecdote · Learning*

The person supposed to supervise the interns wasn't there and he was handed, at random, a small library for reading animated cursors, which was quickly finished. Undisciplined and never having known the working world, he would have needed someone to show him how to do it; the summer was mostly chaos.

> I really could have used a stern hand, like someone who just like keeps me in

## Hanging around the office late earned him the contacts that launched his career

*8:17 · Casey Muratori · anecdote · Network and mentors*

Often staying in the evening during his internship, he followed the smell of the meals served to teams in a shipping period and that is how he got to know Chris Hecker and other programmers. He followed them to their young company instead of going to university (the company came to nothing). Their relationships and their vouching then opened real jobs for him, including RAD Game Tools.

> they had a lot of connections and they would vouch for me being okay, right?

## Getting into the profession takes both visible work and someone who gives you a chance

*11:03 · Casey Muratori · opinion · Learning*

Except for the small group of exceptional people, breaking through has two sides: working a lot and showing it, so that people believe you deserve a chance, and crossing paths with a more experienced person who decides to give it. So there is a real element of luck. Muratori himself got an internship at Microsoft in high school thanks to someone from his town, then went to work with the people he had met there instead of going to university.

> It takes you have to be like hardworking and show that you do this stuff a lot so that someone might believe that we

## Give back the luck you received by recommending passionate young people

*11:36 · Casey Muratori · advice · Leadership*

When he spots a young person doing interesting things who seems passionate about programming, Muratori sends them to his friends who are hiring, telling them to go take a look. He does it because without someone who did that for him, his career wouldn't have happened.

> I am always trying to help people when I see people like uh out there, younger people who are doing

## Beginners: stay pleasant and let your passion show to expand your luck surface area

*13:16 · Casey Muratori · advice · Learning*

Muratori says he can't decide between bootcamp, self-teaching and a degree. His only advice: be pleasant and approachable, avoid what puts off those who could give you a chance, publish things, stream yourself coding, participate, because otherwise nobody has a way to find you. The possible exposure surface has never been so large and nobody needs to ask permission.

> try to participate in things so that you can be seen because we don't have a way to find you otherwise, right?

## Tools and knowledge are free: let curiosity carry you and produce

*14:25 · Casey Muratori · advice · Learning*

Computer or phone, free tools, YouTube: resources that didn't exist before are accessible almost everywhere, even in very poor regions. Whatever the motivation, you can simply make something to get noticed.

> If you have something that's driving you, like pick a thing up, let let the curiosity drive you.

## When chance leads someone to look at you, they should see someone passionate

*14:59 · Steve Huynh · advice · Visibility*

A chance encounter, an event or a visitor on your stream: you don't want to not look like someone who deserves a chance at that moment. You don't need to be the best in the world, only to show that you care a bit more than most.

> You have to show that you're somewhat exceptional.

## Intern or newcomer: use the attention you get by default

*15:31 · Steve Huynh · advice · Visibility*

To those who ask how to get a return offer after an internship, Steve answers that you already have someone's attention and you mustn't waste it (for example by spending the summer partying). Whatever the team, product or stack: impress with what is your own, whether it's getting to the bottom of things or presenting your work very well. You just need to show that you care more than average, not to be the best in the world.

> you have somebody's attention right now. And so like don't squander it.

## A good programmer is recognized by refusing to let slide what they don't understand

*18:51 · Casey Muratori · criterion · Engineering craft*

Muratori looks at whether the person notices details, gets stuck on an unsatisfying explanation and is not content with the box checked to pass code review: they want to know whether the code is really good and how it works. Even if not strong yet, such a person has a good chance of becoming so, because never letting anything slide creates a loop of progress. Most just want to finish or impress.

> they're gonna have that feedback loop of never letting it slide. And when you never let it slide, you just get better and better and better

## Truly caring about your work (ownership) eventually shows

*19:56 · Steve Huynh · criterion · Promotion and levels*

Steve connects what Muratori expects to Amazon's Ownership Leadership Principle: act like an owner, and the stock received is supposed to encourage that. You don't maintain what you don't care about, even if you claim otherwise, and maintenance debt piles up. Whatever the field, if you truly care about something, someone will notice.

> I think ultimately if you care about something somebody will notice

## A "nerd" likes something so much that they don't care what others think

*20:31 · Steve Huynh · opinion · Learning*

For Steve, the passion can be for code, a game, a manga, woodworking or music: what counts is wanting to understand what's going on. In the profession, you want someone who is passionate about code in that way.

> My definition of nerdiness is basically like you like something so much that you don't care what other people think about you.

## Muratori chooses small teams, which he considers the most productive

*21:38 · Casey Muratori · opinion · Career choices*

He has always sought to work in small teams, where the contact with the work is direct. He acknowledges that getting a thousand people to produce something useful is a completely different job, which he respects but which does not interest him.

> found that small teams are the ones who are the most productive.

## The goal is good software, not a "clean code" label

*22:46 · Casey Muratori · opinion · Engineering craft*

He accepts layers and does not dispute what each person calls clean code, which may coincide with what he finds good. His criticism targets certain rules canonized under the name of "clean code", some of which he considers ill-founded.

> I mean, the easiest way to say it is I want good software to the extent that we can figure out how to do it.

## Know how your code runs on the CPU, at a minimum

*23:52 · Casey Muratori · advice · Engineering craft*

To approach a programming problem, you must at a minimum know how the code you write will be executed by the processor. Today a few bad decisions or habits are enough to make software horribly slow: there are performance cliffs that are easy to fall off.

> at a minimum you have to be aware of how what you are writing will be executed on the CPU

## "Clean code" rules (small functions, polymorphism) can keep the compiler from optimizing

*25:33 · Casey Muratori · opinion · Engineering craft*

The cost of a virtual function alone is low if the CPU predicts the branch. The problem comes from accumulation: small methods, virtual getters and setters and late binding atomize the code, and the compiler can no longer reduce the whole stack to a simple operation. Switching to static dispatch, where the type is known, makes the same code fast, especially in a loop, without much more work. Muratori specifies that he is not defending sloppy code or the refusal of layers.

> they atomize the code up so that the compiler can't look at that whole thing

## Small changes in reasoning avoid performance losses with no extra work

*26:37 · Casey Muratori · advice · Engineering craft*

A function that is catastrophic with dynamic dispatch, especially in a loop, becomes fine with static dispatch. Programmers do not necessarily have to work much more: they just need to know the difference.

> they don't necessarily have to do a tremendous amount more work. They just have to know the difference between those.

## The best interviewers choose about 30% better, the worst do worse than chance

*27:45 · Steve Huynh · figure · Technical interview*

Steve reports the words of a Bar Raiser who trained him: the best interviewers are better by about 30%, but still let through people they shouldn't and reject good ones. The worst do less well than a coin toss. According to Steve, neither Amazon, nor Google, nor Meta has solved the hiring problem.

> And then they said that the worst interviewers were worse than random chance.

## An interview measures programming skill, not future productivity

*28:49 · Casey Muratori · opinion · Technical interview*

Muratori thinks he can always determine whether someone knows how to program, but no interview tells whether they will be productive at your company. You can see whether they were in the past, not whether they will stay so. He considers this second half possibly unsolvable.

> I think that I can always do an interview that can tell whether someone knows a lot about programming. I do not think there is any way to tell whether they will be productive.

## The "drill down" interview: have the candidate teach their own code down to the implementation detail

*29:54 · Casey Muratori · method · Technical interview*

A method learned from Chris Hecker: discuss, pick a piece of the candidate's work from the resume yourself, go down to a literal implementation detail and ask them to teach it to you. A good programmer always manages it, a weak one doesn't, and Muratori says he has never seen it fail. It works better when the interviewer is from the same field and can steer toward what they know.

> you go all the way down to a literal implementation detail and you make them teach you that thing.

## The interviewer chooses the topic to dig into, not the candidate

*29:54 · Casey Muratori · method · Technical interview*

Muratori reads the resume and then picks a past piece of work himself to go deeper into, so that the candidate cannot bring their prepared topic, while staying on something they really did.

> You narrow in on something of your choosing so that they don't really have the ability to pick it.

## LeetCode and interview system design don't resemble real work

*31:32 · Steve Huynh · opinion · Technical interview*

Coding questions (reversing a linked list, a binary tree) have nothing to do with daily work. Neither does the system design interview: you don't design the Twitter feed in 30 minutes with a stranger, that takes far more effort, detail and coordination.

> Does not resemble system design in the slightest.

## During the drill down, the interviewer plays ignorant without setting traps

*32:08 · Casey Muratori · method · Technical interview*

He has the candidate teach him things he sometimes already knows: he isn't trying to mislead, but he feeds no answers and lets the candidate do the work. A candidate who is comfortable discussing technical matters with him is the condition for a good interview.

> I do already know. So I don't I I'm acting dumb in this.

## Ask about the candidate's work to put them on safe ground, then add constraints

*32:41 · Casey Muratori · method · Technical interview*

Starting from code the person wrote puts them at ease and gets them reasoning as they do at work, instead of testing them on an exercise they memorized or have never seen. If they don't understand their own code, that is already strong information. Then come the curveballs, for example: and what if it had to be done in 30 milliseconds, or without such and such component?

> If you focus on something the person has done, it's coming from a place of comfort already.

## Not understanding code you wrote is a very strong signal

*32:41 · Casey Muratori · criterion · Technical interview*

A good programmer remembers how they did things, even 30 years later, with a few inaccuracies. If they don't understand their own code, Muratori concludes that they are probably not the right person. Exercises learned by heart, on the other hand, don't help him judge.

> this code that they worked on, that they wrote and they don't understand it, that's already very good information to me

## Drill down question: "Which part of this code did you write, and how was it structured?"

*36:29 · Casey Muratori · question · Technical interview*

After "tell me about code you wrote yourself," he follows up: which back end, which language, which part exactly, how the program was structured, then what type of request comes in and how the client object is obtained. He is trying to see whether the candidate can keep going down into the details indefinitely. The long version would walk through the whole system, for example locking tickets across several machines.

> walk me through kind of like roughly how that was structured this this Java program that that's handling these tickets

## Example of Steve's answer on a ticketing system: two-step booking and seat fragmentation

*37:03 · Steve Huynh · example · Technical interview*

On a Ticketmaster clone in Java split into web services, he explains the big on-sales where traffic peaks at the opening and you can't sell a seat twice: a search locks the tickets ("encumber"), the customer has 15 minutes to pay, then the timer puts them back on sale. He adds the problem of unsellable isolated seats, close to malloc memory fragmentation, unsolved in general. The answer is good because it gives the constraints, the mechanism and a specific hard problem.

> You would search and encumber these tickets >> and then you had a lock on them basically.

## Dig down to the hard problem: "the tickets need to be locked across several machines"

*38:09 · Casey Muratori · question · Technical interview*

The full version of his interview walks through the whole system and pushes toward the difficulty, here locking seats with several servers, by following up again and again. If the candidate keeps answering in depth, they are clearly competent enough for the job; you see it very quickly.

> you have multiple machines and the tickets need to be locked, right?

## Unsellable single seats: a fragmentation problem like in memory allocation

*39:49 · Steve Huynh · example · Engineering craft*

Some sales leave lone seats that nobody wants, while customers ask for adjacent spots. After research, Steve related it to malloc: fragmentation is not a solved problem, it depends on the frequency and size of the requests. Bringing such a problem yourself shows depth in an interview.

> it's very similar to Maloc.

## The drill down works better between people from the same field

*40:55 · Casey Muratori · criterion · Technical interview*

An interviewer from the field knows the typical difficulties and can steer the discussion to check that the candidate knows them. Outside the field, as for him facing a ticketing system, he follows what seems interesting and it still works, less well. In practice you generally hire in your own discipline.

> it still kind of works but it works better if you and and you always presumably would be interviewing someone in the similar

## Amazon bets on behavioral questions because the past predicts the future

*42:03 · Steve Huynh · criterion · Behavioral interview*

To judge whether the candidate will succeed in the job, Amazon asks questions like "tell me about a tough deadline": they want to see whether the candidate has a story, because the team will have deadlines. The company relies heavily on past performance as an indicator of future performance, and other companies are starting to imitate it.

> we really index on past performance, right? As an indicator of

## "Tell me about a time you had to deal with a tough deadline"

*42:03 · Steve Huynh · question · Behavioral interview*

A typical Amazon behavioral question: they check that the candidate has a story and how they would act, because deadlines are constant in software.

> you know had to deal with a a tough deadline.

## Choosing not to follow the hype around AI

*43:07 · Casey Muratori · opinion · AI*

He does not necessarily consider it overrated: it simply does not interest him. With so much money and attention on the subject, what has to happen will happen without him, and he does not hold it against those who talk about it.

> there's so much money and so much attention being paid to it. I don't need to care.

## A beginner should consider a plan B in the face of AI

*45:24 · Casey Muratori · opinion · AI*

Muratori, who says he is indifferent to AI and prefers to program himself, thinks that if he were starting out today he would ask himself whether he needs a backup plan, for example law or medicine, protected professions. Nobody knows how far these tools will progress. If programming stopped being paid, it would become a hobby for him.

> getting into the industry now I definitely would consider like oh should I you know should I have a backup plan

## What interests him is understanding and writing the code himself

*46:31 · Casey Muratori · opinion · Learning*

Having an AI recreate Quake 2 doesn't appeal to him: he wants to know how the texture mapper works and rewrite it, today with SIMD suited to current hardware. AI would only serve him as an assistant for tasks he didn't want to do, such as checks.

> I want to get into that code. I want to write it myself.

## Performance is once again a topic people talk about

*47:03 · Casey Muratori · opinion · Engineering craft*

Five years earlier, he would have named it as the most underrated topic; he judges that this battle is being won because many people talk about it now.

> 5 years ago, I would have said performance, but I think we've actually been sort of winning that war.

## The question of intellectual property for AI-generated code is not settled

*47:38 · Casey Muratori · opinion · AI*

Muratori calls current training theft and thinks the problem will have consequences: if the code an LLM produced in your codebase turned out to be used without a license, what would happen to the company and the code? Companies are charging ahead and putting off lawsuits until later, and the subject should be discussed more.

> if right now you're putting code into your codebase that's being spit out by an LLM

## Without fair sharing, AI risks a strong backlash

*50:25 · Casey Muratori · opinion · AI*

Society has to reach a solution considered fair; a few companies taking everything is not one. He fears very negative reactions that would harm computing and AI, and a long road made of conflicts before any utopia.

> a bunch of AI companies taking all the money is not really a very acceptable version of that.

## Publishing online is not consenting to the training of a model

*52:05 · Casey Muratori · opinion · AI*

Sharing rested on an implicit contract between humans: you know what another human will do with an article or a course. Laws and creators did not envision LLMs, so nobody consented to it. He thinks this has to be addressed.

> the societal contract was between humans.

## Creators should be paid or be able to remove their content from models

*53:44 · Steve Huynh · opinion · AI*

Steve observes that the latest models know who he is and likely contain all his writing, without permission. He acknowledges that these tools are very useful because they were trained on all of this, but asks for either a fair share of the profits, or the right to refuse indexing and have his work removed.

> either share some of the profits with me in an equitable equitable way or allow me to say I don't want my stuff to be indexed.

## He would have liked music or law, but would not have dared to do music

*54:50 · Casey Muratori · anecdote · Career choices*

Without tech, he would probably have been a lawyer: he likes to argue and listens to Supreme Court oral arguments. He would have loved a career in music, but the difficulty of making a living from it scared him too much, and programming fulfills him more than law would.

> I think I was always too scared of just how hard a career that really is to ever go into it.

## Programming pays well beyond the very top, unlike music, but that may change

*55:55 · Casey Muratori · opinion · Career choices*

A programmer in the top 10% lives very well, whereas in music you have to be in the top 1% or 0.1%, for equal talent. Muratori says he was lucky to live in an era where he was well paid for what he would have done anyway, and warns that automation could put an end to this situation.

> We live during this era where, you know, I consider myself to have gotten lucky where I could get a good paycheck

