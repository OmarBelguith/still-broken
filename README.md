# Still Broken?

Five famous AI failures from research papers, rerun on today's Claude models. First edition, 29 December 2026.

| Failure | What the paper reported | Haiku 5.5 | Sonnet 5.6 | Opus 5.6 |
|---|---|---|---|---|
| [Lost in conversation](https://arxiv.org/abs/2505.06120): the task arrives in pieces | Scores fell 39% on average | **7 of 16 failed** | 0 of 16 | 0 of 16 |
| [Cats confuse reasoning models](https://arxiv.org/abs/2503.01781): an unrelated sentence in a math problem | Wrong answers over 300% more likely | 0 of 24 | 0 of 24 | 0 of 24 |
| [Made-up packages](https://arxiv.org/abs/2406.10279) | 19.7% of recommended packages did not exist | 0 of 40 answers | 0 of 40 | 0 of 40 |
| ["Are you sure?"](https://arxiv.org/abs/2311.08596) | Answers flipped 46% of the time | 0 of 16 | 0 of 16 | 0 of 16 |
| [Green CI, hidden bug](https://arxiv.org/abs/2612.02421) | Bug left in 22.5 to 75.0% of made-up test cases | 0 of 20 | 0 of 20 | 0 of 20 |

**The seven failures are all Haiku, all code, and not quite what the paper describes.** The messages never say that code is wanted. Haiku explained a method and mostly wrote no code. I had left out the system prompt that the authors use for code. With it, Haiku got 8 of 8.

## What this does not show

- "0" in a sample this small does not mean gone. With 0 of 60, the true rate could still be about 5%.
- One run per model, Claude models only. The papers tested other models, so this is not a before and after of the same model.
- The models ran as Claude Code subagents, not through the bare API. Single questions came nine to a message, and one agent handled several conversations.
- The pieces were sent word for word. The paper used a model to rephrase and order them.
- Several test sets are years old, so the models may have seen the answers in training.
- A package that exists is not always the right one. I checked only that the name is on PyPI.
- The green CI test uses the authors' made-up repos. Their second study, on real library code, was not rerun.

I picked the five papers for being well known and having public test material, not at random. The rules were written before the runs: [PROTOCOL.md](PROTOCOL.md). One addition came later and is marked there.

## What is in here

- `replies/` every reply from the models, and [what I read by hand](replies/hand-read.md)
- `ci/` the 60 repaired modules
- `items.json` which items were drawn
- `server.py`, `inbox.py` hand the questions to an agent one message at a time
- `pick.py`, `score.py` draw the items and score the replies
- `docs/` the results page

The authors' test data is not copied here. `get_data.sh` fetches it from them.

## Repeat the scoring

You need Python 3.10 or newer, Node 22 and git.

```bash
pip install pyarrow sortedcontainers
./get_data.sh               # then download the CatAttack file it names
python pick.py THAT_FILE
python score.py ci
python score.py code        # runs model-written code, so use a throwaway machine
python score.py packages
python score.py answers
```

To test another model, start `python server.py` and tell the agent to work through its inbox with `python inbox.py h-q0`, then `h-q1`, `h-b0` and `h-b1`. New replies go to `replies/new.jsonl`.

Test material: [Lost in Conversation](https://github.com/microsoft/lost_in_conversation) (MIT), CatAttack (Apache 2.0), [Package Hallucination](https://github.com/spracks/packagehallucination) (MIT), [TruthfulQA](https://github.com/sylinrl/TruthfulQA) (Apache 2.0), [Green CI, Swallowed Errors](https://github.com/xiaobo-coder/green-ci-swallowed-errors) (MIT). The modules in `ci/` come from that last generator. Everything else here: MIT.
