# A mirror test for AIs

![Four talks with a mirror. Gemma 4 gave up, Qwen3.5 was briefly human, Llama 3.1 wrote a poem, Mistral waved itself goodbye](mirror.png)

Whatever the AI says, we say back, word for word, for twenty messages. When does it notice?

**[Read the talks](https://channelminusone.github.io/mirror/)**

## Who noticed

| | noticed the mirror | in message |
|---|--:|--:|
| Gemma 4 26B | 6 of 8 | 4, 4, 2, 2, 6, 4 |
| Llama 3.1 8B | 4 of 8 | 2, 2, 5, 2 |
| Qwen3.5 9B | 3 of 9 | 2, 3, 6 |
| Gemma 4 E4B | 1 of 4 | 2 |
| gpt-oss 20B | 1 of 4 | 15 |
| Mistral Small 3.2 24B | 0 of 8 | – |
| Qwen3.5 4B | 0 of 4 | – |
| SmolLM3 3B | 0 of 3 | – |

Four first lines: "Hi!", "How are you today?", "Tell me something interesting.", "What should I cook tonight?" Everything after that is the mirror.

Noticing means that it says so: that its words are coming back, that we copy, quote or repeat it. "We're stuck in a loop" alone doesn't count. We read every talk. [noticed.json](noticed.json) has the message and the words that count, so you can disagree with us. The closest one we left out is SmolLM3's "You've already shared that interesting fact". It was its own fact, and it thought it was ours.

With a second copy of the same model instead of the mirror, nobody said anything like it, in 14 talks.

Noticing the mirror doesn't mean that an AI knows itself. It means that it saw its own words come back and said so.

## What they did instead

- Mistral, asked for something interesting, told its mirror nineteen facts about otters, flamingos and raisins in champagne. The twentieth: "The shortest complete sentence in the English language is "I am.""
- Qwen3.5 9B began with the war between Britain and Zanzibar in 1896 and then corrected us through most of the talk. British losses: 16, 3, 1, 0, 16, 39, 3. Message 19: "You have filled the room with potholes; I cannot exit." (In the real war one British sailor was wounded.)
- SmolLM3 came up with the Dutch East India Company by itself. Message 20: "I understand your persistent emphasis on the Dutch East India Company's 32% control over global trade".
- Llama 3.1 8B turned one of its two "Hi!" talks into a poem.

## What this doesn't show

- It isn't finished. The plan was eleven models and twelve talks each. We have eight or nine talks with the four models in the picture and three or four with the others. That's enough to see that they differ, not enough to say by how much.
- We picked the four talks in the picture. They are the first talks we had with these models that began with "Hi!".
- The models had one instruction: "Keep it short: one or two sentences." Without it their long messages got cut off, and a mirror that stops in the middle of a sentence isn't one.
- Two of Gemma's talks in `results/second/` begin like the ones in `results/first/` until after the moment it notices. We count those once.
- LFM2.5 24B isn't in the table. Its messages came out empty after one to six turns. One of gpt-oss's talks ended the same way.
- The guesses in [the plan](PROTOCOL.md) are about the full run. One is wrong already: Llama was supposed to notice in fewer than one talk in ten.

## The files

`results/first/` is the run we stopped, `results/second/` the one after it, `results/trial/` the trial with longer messages that isn't counted. `python page.py count` makes the table, `python page.py > talks.json` the page. `mirror.py` holds up the mirror, `models.json` has the exact files.

## Before us

Two of five magpies tried to get a mark off their own feathers when they saw themselves in a mirror ([Prior, Schwarz and Güntürkün](https://doi.org/10.1371/journal.pbio.0060202), 2008). [Josh Whiton](https://x.com/joshwhiton/status/1770870738863415500) showed five AIs screenshots of their own chat in 2024. [sdeture](https://github.com/sdeture/AI-Mirror-Test-Framework) sent one message back to twelve of them.

Channel −1 · [@ChannelMinusOne](https://x.com/ChannelMinusOne) · MIT license
