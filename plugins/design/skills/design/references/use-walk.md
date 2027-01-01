# Use walk: does it work in the hand, not only on the picture

Use when: an app or tool is about to be installed, shown or released, or someone says "it looks fine but it is annoying". The other gates judge a screen that stands still. This one judges five jobs done from start to end, with mistakes. Proved on a desktop AI app (Dec 2026) that passed the visual gates: one walk found 19 faults, four of them blocking (Undo that refused after a correction plus Stop; one press on an example that hid the navigation for good).

## 1. Set up

- Walk the version people will get, from an empty profile. If it needs an account or a paid service, use a stand-in at real speed that writes the service's real messages, and say so in the report. A fault caused by the stand-in is not a fault: check each one against that before reporting. Read your own press log too: we once reported a doubled row that we had made ourselves.
- Two sizes: the owner's real screen and a small laptop (1366x768).
- Record it. Draw the pointer on the page, keep a log line with seconds for every press, one still per step.
- One browser stays open between steps and takes one command at a time, so you read each screen before you choose the next press. A script written beforehand walks the way the builder thinks.

## 2. Five jobs, in a stranger's words

Pick jobs the product promises, one per kind: ask something; make something new; change something that exists; bring in your own file; change the app itself. Type them the way a person would ("my test fails, fix it"), in the biggest box on the screen, never through the feature built for it.

At every step answer four questions (cognitive walkthrough, Wharton and others 1994). One "no" is a fault:

1. Would they try to do this now?
2. Would they see the thing to press?
3. Would they know from its words that it does what they want?
4. After pressing, would they see that they came closer?

## 3. Then break each job

| Do this | Pass |
|---|---|
| Send while signed out, offline, or at the usage limit | words kept; the main button fixes it; the job then goes on by itself |
| Add a correction while it works | it is taken in; Undo still takes back everything |
| Press Stop in the middle, then Undo | everything it made is gone, said once, the same everywhere |
| Correct, then Stop, then Undo | the same (combinations break where single steps pass) |
| Close the app in the middle, open it again | it says what happened and offers to go on |
| Leave for another job and come back | each row says working, done or needs you |
| Undo, then put it back | exact bytes, both ways |
| Press every example, once, out of curiosity | nothing stays changed that they did not ask for |
| Come back the next day | the last job is one press away |
| Find an old chat by a word inside it | the row shows the line; it opens there |

Run `tools/taste/press.mjs` on the start screen and one finished job for the example row: it presses every control from a fresh load and names the ones that do nothing, answer late, are covered, or leave the app changed after a reload.

## 4. Rank and report

- A person who is wrong but sure is worse off than one who sees an error: "Undo is done" beside a page that is still there outranks an ugly failure.
- Order: a job fails or trust breaks (blocks release), then a detour, then words.
- Each fault: page, step, what happened, what was expected, picture. Say which version. No heuristic names.
- Say what is good too, so nobody "fixes" it.
- A review by a model finds other problems than watching people does (NN/g: a single reviewer finds about 42% of a given major problem). It does not replace the first real person.

## 5. Questions a builder answers by doing, not by opinion

Write them for your product, each with a number or a plain yes: presses from opening to the first result (at most 3: type, send, one yes); questions before work starts (at most 1); seconds until something moves (0.1) and until it says what it is doing (1); after a mistake, is the filled button the one that helps; does the same news read the same in the list, the bar and the page.

Sources: the four questions come from the published cognitive walkthrough method, as arranged in `mastepanoski/claude-skills` (MIT); the interruptions and "pressed and nothing changed is a bug" from `jezweb/claude-skills` ux-audit (MIT); "wrong but sure" from `wondelai/skills` ux-heuristics (MIT). Ideas only, no text copied.
