# Best AI Shorts Formula — Lock Hook, Caption & Retention

A compact, repeatable formula for making AI Shorts (60 seconds or under):
a hook template for the first two seconds, a caption system, and a
retention beat map — applied beat by beat to the example Short
"I Let My AI Farm a Testnet While I Slept".

## How it works

`main.py` writes the formula (279 characters) to `/output/entry.txt`:

> HOOK 0-2s: alarm 06:00, bal. up; 'AI farmed while I slept?' - say 'I woke up richer.' CAPS word-by-word bold white, yellow=$/#, lower-3rd. BEATS 3-12 agent 2:00/3:30/5:00 1 line ea; 13-20 1 fail; 21-26 bal now; 27-30 'What breaks tomorrow?' TOOLS GPT-4o+11Labs+CapCut 9:16/30fps.

## The three locks

- **Hook (0–2s):** phone alarm at 06:00, wallet balance moved overnight.
  On-screen line "AI farmed while I slept?", spoken line "I woke up richer."
  The open loop: how did the balance move while its owner slept?
- **Captions:** word-by-word, bold white, money and numbers highlighted
  yellow, placed in the lower third.
- **Retention:** 3–12s the agent's moves at 02:00, 03:30 and 05:00, one line
  each; 13–20s the one thing that went wrong; 21–26s the balance now;
  27–30s the loop question "What breaks tomorrow?" — which also opens
  the next Short in the series.

## Tool chain

Script with GPT-4o, voice with ElevenLabs, captions and cut in CapCut,
vertical 9:16 at 30 fps.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

## Competition

make.fun — Best AI Shorts Formula — Lock Hook, Caption & Retention
(`u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703`).
License: MIT.
