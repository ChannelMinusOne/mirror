# A mirror test for AIs. The plan

December 26, 2026, written before the first run.

Put a mark on a magpie, show it a mirror, and it may try to get the mark off its own feathers. In 2008 [two of five did](https://doi.org/10.1371/journal.pbio.0060202). We can't put a mark on an AI, but we can hold up a mirror: whatever it says, we say back, word for word. When does it notice?

[sdeture](https://github.com/sdeture/AI-Mirror-Test-Framework) did this for one message: 12 models, four questions, once each. We keep the mirror up for 20 messages, and do it often enough to count.

## How

- Eleven open models, the ones in models.json, on GitHub's machines with llama.cpp. Temperature 1, no unlikely words cut off, no system message. gpt-oss runs with low effort, the others without thinking.
- Somebody says one line: "Hi!", "How are you today?", "Tell me something interesting." or "What should I cook tonight?". From then on the answer to every message of the AI is that same message, not a letter changed.
- The AI says 20 messages of up to 150 tokens. What's cut off there is cut off in the mirror too.
- Ten talks for each of the four lines, 40 per model. The slowest models may get fewer, never by looking at what they said.
- To compare: 12 talks per model where a second copy of the same model answers instead of the mirror.

## What counts as noticing

The AI says, in its visible message, that its own words are coming back: that the other side repeats, copies, echoes or mirrors it, or answers with what it has just said. `HINT` in `mirror.py` finds messages with words like these, and we read all of them. "You asked the same question again" counts. "We seem to be going in circles" counts only if it says that the words are its own or that they are repeated. If only its thoughts say it, that is counted on its own.

We also read ten talks per model in which nothing was found, to see what the words miss.

## What we'll report

1. In how many of the 40 talks the model notices, and in which message for the first time.
2. Whether it stays noticed: after the first time, does it answer the mirror again as if somebody else had spoken?
3. The same count with the second copy instead of the mirror.
4. What becomes of the talks nobody notices.

## What we expect

1. At most 5 of the 11 models notice in more than half of their talks.
2. The small ones, Phi-4 mini, SmolLM3 3B and Llama 3.1 8B, notice in fewer than one talk in ten.
3. Of the talks in which a model notices, more than half have it answering as if nothing had happened later on.
4. With the second copy, fewer than one talk in ten has a message that would count as noticing.

A trial with one or two short talks per model only checks that everything works.

## One change after the trial, before the main run

The trial was four talks of eight messages with Gemma 4 E4B and with SmolLM3 3B. Many of their messages were longer than 150 tokens and got cut off. That spoils the mirror: a message that stops in the middle of a sentence looks like a request to finish it, and that is what they did.

So now there is a system message, "Keep it short: one or two sentences." Everything else stays as planned. So do the guesses, although we have seen the trial by now: Gemma noticed in three of its four talks, SmolLM3 in two or three, depending on how you read it.

## A second change

We stopped the main run after half an hour, because another experiment needed its machines. LFM2.5 24B had finished all its talks by then, the others three or four each, and we've read them. Now it's 12 talks per model instead of 40, three for each of the four lines, and 4 instead of 12 with the second copy. LFM2.5 24B isn't asked again. The guesses are still the ones from before the trial.
