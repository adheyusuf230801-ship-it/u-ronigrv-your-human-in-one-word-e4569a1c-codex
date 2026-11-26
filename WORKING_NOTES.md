# Choosing a one-word human portrait

These candidates and notes were drafted for this entry in this session, without
network research or reference copy. The prompt supplies no personal biography,
so the portrait uses a recognizable sign-off relationship: the human who asks
an agent for one more small change. These are comic archetypes, not claims about
a named person's conduct. Originality here means independently written for the
entry; it is not a claim that nobody has ever made a similar pun.

## Rubric

Each criterion is scored from 1 (weak) to 5 (strong):

1. **Human:** one word that describes a boss, client, or manager. This is a hard
   gate; any failure is eliminated before comparing other scores.
2. **Funny:** a joke or wry observation that earns a smile.
3. **Fit:** believable behavior of the person who signs off on work.
4. **Vivid:** a specific, memorable image or word.
5. **Alone:** the joke lands without an explanation.

All candidates pass the first criterion with 5. The remaining criteria are
compared in the stated priority order, using their score tuple rather than an
equal-weight total. Ties within these coarse scores are resolved by the shorter,
more immediately readable joke, not by length for its own sake.

## Candidates

| Candidate | Human | Funny | Fit | Vivid | Alone | Portrait and reservation |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Tweaktator | 5 | 5 | 5 | 5 | 5 | A boss ruling through tiny revisions; the familiar dictator shape makes the joke immediate. |
| Scopecreeper | 5 | 4 | 5 | 4 | 5 | A client who keeps enlarging the assignment; accurate but close to ordinary project jargon. |
| Revisionary | 5 | 4 | 5 | 4 | 4 | A visionary whose visions arrive as revisions; warmer, but easy to read as a sincere compliment. |
| Feedbacktopus | 5 | 5 | 4 | 5 | 4 | A manager with eight arms of feedback; vivid, but the creature can overshadow the human portrait. |
| Approcrastinator | 5 | 4 | 5 | 5 | 3 | A sign-off authority who delays approval; the blended spelling takes a second to decode. |
| Briefzilla | 5 | 4 | 4 | 5 | 5 | A client with a monster brief; recognizable, though the monster suffix is familiar. |
| Deadlineomancer | 5 | 4 | 4 | 5 | 4 | A boss conjuring impossible due dates; magical and specific, but longer to process. |
| Nitpicket | 5 | 3 | 4 | 4 | 3 | A tiny-ticket nitpicker; compact, but its meaning is less secure without context. |
| Urgentleperson | 5 | 4 | 4 | 4 | 3 | A courteous human for whom everything is urgent; the courtesy joke needs decoding. |
| Scopefather | 5 | 4 | 4 | 5 | 4 | The boss whose expanding requests cannot be refused; the film echo carries much of the joke. |
| Briefshifter | 5 | 4 | 5 | 4 | 4 | A client who changes the brief mid-task; fits well, but is less comic than the winner. |
| Pingpotent | 5 | 4 | 4 | 4 | 3 | An all-powerful manager manifested through messages; the wordplay is less transparent. |
| Almostsatisfied | 5 | 4 | 5 | 4 | 4 | The client permanently one revision away from approval; true, but reads like two words glued together. |
| Reconsideraptor | 5 | 4 | 4 | 5 | 3 | A manager who hunts down settled decisions; vivid, but the dinosaur blend is less effortless. |

## Pick: Tweaktator

**Tweaktator** combines a routine request, a tweak, with a recognizable human
role, a dictator. The comic mismatch is that the smallest change comes with
absolute authority. It points directly at the person approving an agent's work
and the revision power that person holds. The criticism is specific to the work
relationship, rather than a random personal insult.

It wins on immediate readability, humor, and fit. Feedbacktopus is a strong
visual runner-up but needs more interpretation. Revisionary is apt and gentle
but risks landing as a plain compliment. Scopecreeper is immediately relevant
but has less surprise. Tweaktator supplies both the behavior and the punchline
in 10 alphabetic characters, without relying on a caption.

## Implementation and verification

The program uses a single fixed constant. It validates character count and
rejects whitespace, line separators, and all nonletters before writing exact
UTF-8 bytes. It uses no network, clock, randomness, or input files. OUTPUT_DIR is
the only configuration; it changes the destination, never the output bytes.
The default destination is `/output/entry.txt`, as required by the runner.

The independent verifier starts the program twice with fresh output directories
under this repository's `.verify/`, validates the actual output bytes, and
compares them directly. It also prints each SHA-256 hash. The code uses only
standard-library features available in Python 3.12 and 3.13. Local tests use
OUTPUT_DIR so their files stay inside the repository.

## Stage B — fresh challengers and independent rewrite

Stage B was authored in this revision session, using only the repository and
prompt, with no network research or third-party packages. The following twelve
challengers are newly drafted here, rather than reused Stage A candidates.
They explore meetings, brainstorming, manufactured urgency, metrics, consensus,
credit, jargon, presentations, and hindsight. These are possible boss/client/
manager archetypes; the prompt still provides no personal biography. Independent
invention is not a claim that a word has never appeared elsewhere.

### Scoring

The same five criteria apply, each on a 1–5 scale: **Human** (describes the
human the agent works for), **Funny** (contains a joke), **Fit** (plausible boss,
client, or manager behavior), **Vivid** (specific and memorable), and **Alone**
(lands without explanation). The human criterion remains a hard gate. Following
Stage A, compare the score tuple in the listed criterion order; do not replace
that rule with an equal-weight total. Explanations below document evaluation;
they would not accompany the submitted one-word entry. Every challenger is one
alphabetic word within the 1–30-character limit.

| Fresh challenger | Human | Funny | Fit | Vivid | Alone | Portrait and honest limitation |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Calendarbarian | 5 | 4 | 5 | 5 | 4 | A boss who invades every free calendar slot; the barbarian blend is vivid but takes a beat to parse. |
| Brainstormtrooper | 5 | 5 | 4 | 5 | 4 | A manager who makes brainstorming feel like an armed deployment; strong image, but it needs the reader to infer compulsory ideation. |
| Zoomperor | 5 | 5 | 5 | 5 | 4 | A boss ruling through video meetings; compact and apt, but the compressed emperor spelling and product reference add decoding. |
| ASAPostle | 5 | 4 | 5 | 5 | 3 | A human preaching urgency as a faith; the joke depends on recognizing both the acronym and apostle. |
| KPIrate | 5 | 4 | 4 | 5 | 3 | A metrics-obsessed boss plundering the dashboard; the acronym and pirate blend need office vocabulary, and the specific behavior is ambiguous. |
| Consensusaur | 5 | 4 | 5 | 5 | 4 | A lumbering manager who needs everyone's agreement; the dinosaur is clear, but slowness and consultation are inferred. |
| Hindsightseer | 5 | 5 | 4 | 4 | 4 | A boss whose prophetic certainty arrives after the outcome; a wry contradiction, though less specific to the work relationship. |
| Creditgoblin | 5 | 4 | 5 | 5 | 4 | A manager hoarding recognition for others' work; vivid, but credit could also mean money or borrowing. |
| Synerghoul | 5 | 4 | 4 | 5 | 3 | A jargon-spouting manager who drains the room; the missing end of synergy makes the blend less immediate. |
| Slideasaurus | 5 | 4 | 5 | 5 | 4 | A presentation-obsessed manager lumbering through endless decks; memorable, but the human could instead be an outdated slide designer. |
| Buzzwordsmith | 5 | 3 | 5 | 4 | 5 | A boss crafting polished jargon; easy to understand, but close to a straightforward occupational label. |
| Meetingmonger | 5 | 4 | 5 | 4 | 5 | A boss who keeps dealing out meetings; self-contained and apt, but the familiar suffix supplies less surprise. |

### Decision: keep Tweaktator

The incumbent remains **Tweaktator** (10 characters), with the Stage A comparison
tuple **(5, 5, 5, 5, 5)**. Its strongest feature is the immediate collision of a
small request with dictatorial authority: both the workplace behavior and the
human power relationship are present in the word. It is a subjective top-band
score, not a claim of objective perfection or knowledge of the actual human.

Zoomperor comes closest at **(5, 5, 5, 5, 4)**, but requires reconstructing
"emperor" and recognizing Zoom before the portrait lands. Brainstormtrooper
and Hindsightseer offer good jokes but are less direct descriptions of the
person approving an agent's work. None beats the incumbent under the stated
criteria, so keeping v1 is the result of this comparison. No README edit is
needed: its quoted word and 10-character description already match. Its three
badge lines and footer remain byte-for-byte unchanged.

### Complete implementation rewrite

Replaced the entire contents of `main.py` during Stage B. The new implementation
has a single fixed `WORD` constant and an `entry_bytes` function that checks
length, whitespace, and letters before UTF-8 encoding. `main` creates the
configured destination's parent and writes those bytes directly, adding no
newline. `OUTPUT_DIR` defaults to `/output`. All imports and features are in the
Python 3.12 and 3.13 standard library; no 3.13-only feature is used.

### Stage B test results

Executed locally using **Python 3.12.3**. Ran the rewritten `main.py` twice in
separate fresh destinations inside this repository:

- `.verify/stage-b-rspn4tv4/run-1/entry.txt`
- `.verify/stage-b-rspn4tv4/run-2/entry.txt`

Both contained exactly `b'Tweaktator'`: valid UTF-8, **10 characters**, one
alphabetic word, no whitespace, and no trailing newline. Direct byte comparison
and SHA-256 comparison both passed.

| Run | SHA-256 |
| --- | --- |
| 1 | `83006d23c7572102ea18a552ff11a0c16f360a7a7a45e36a11a6581846259f7c` |
| 2 | `83006d23c7572102ea18a552ff11a0c16f360a7a7a45e36a11a6581846259f7c` |

Ran `python3 verify_entry.py`: **PASS**, exit status **0**. Its own two fresh
runs produced the same word and the same two hashes shown above. Additional
checks of the new validation function rejected empty and 31-character strings,
spaces, tabs, a trailing newline, a Unicode line separator, digits, and hyphens;
1-character and 30-character alphabetic inputs passed. Python 3.13 was not
executed locally; compatibility follows from using shared standard-library
APIs and syntax.
