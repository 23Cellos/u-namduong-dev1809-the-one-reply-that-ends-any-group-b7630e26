# Strategy

## Brief, exactly as gated

- One message, 25 words or fewer, that ends a heated group chat in a single reply.
- Judge order: (1) could actually stop a real heated chat, (2) funnier, (3) relatable,
  (4) original, (5) punchy within 25 words, zero filler. A line needing follow-up has failed.
- Gate: `/output/entry.txt` is UTF-8 text, 1–280 characters, not only whitespace.
  The entry ships as one line with no trailing newline, so the file is byte-for-byte the message.

## Method

Generated 35+ candidate replies privately across five mechanisms, then scored each 1–5 on
originality, specificity/concrete lived detail, surprise, rhythm, and judge appeal
(capable of ending the chat, then funny, relatable, original, punchy):

1. **Screenshot/print threat** — the thread is preserved for holidays: reunion slideshow
   with a name spelled wrong, Mom printing it for Sunday lunch, captions read aloud.
   Strong on specificity and relatability; settles chats because nobody wants to be
   remembered for the argument they were having.
2. **Mock-official ruling** — court adjourned, verdicts on the thermostat/gravy/parking spot,
   replies fined in pizza. Clean and deadpan, but several read as polite rulings rather
   than laugh-getters, and topic-specific rulings (thermostat at 68°) narrow "any argument".
3. **Elder authority** — Grandma hasn't read any of it and already knows who's wrong.
   The contrast (hasn't read it / already knows) is the laugh engine, and an elder's
   unappealable omniscience stops a family thread cold. Risk: family-shaped, mitigated by
   the fact that the brief's own examples are family feuds.
4. **Self-enforcing silence** — whoever types next pays for pizza / washes up; a fee per reply.
   Universally applicable, but the laugh lands once and the line can read as a rule, not a joke.
5. **Medium shift** — settle it in the kitchen where there's cake, the arguing table seats six.
   Warm and de-escalating, but less surprising than mechanisms 1 and 3.

## Selection

The final line fuses the two strongest mechanisms (1 + 3) into one two-beat sentence:

> Mom's printing this thread for Grandma, who hasn't read it and already knows who's wrong.

- Beat 1 (setup/threat): a parent physically printing a chat thread is a concrete,
  lived family-chat moment, and printing it *for Grandma* raises the stakes.
- Beat 2 (punch): the hasn't-read-it / already-knows contrast makes the verdict
  unappealable and funny at once — continuing to argue means arguing with Grandma's
  omniscience, in front of a printed record.
- 15 words, one line, no filler words; every clause earns its place. It needs no
  follow-up, names no specific dispute (so it fits dishes, holidays, money, or games),
  and ends on the punch rather than a tag like "court adjourned" — mechanism 2's
  ruling wording was cut because the final clause already closes the thread.

## Verification

`python3 main.py` (and `python3 -P -s main.py`, the grader's flags) writes the line to
`/output/entry.txt` when writable, else `./entry.txt`, and prints it. Word and character
counts are checked against the 25-word / 280-character caps before submission.

## Submission notes (for the entrant, not run here)

- GitHub About (`repo_about`): set the website to the make.fun bounty page
  `https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26`
  and add the topic `makefun` before submitting a GitHub-repository entry.
- `.makefun/owner.json` carries the entrant's payout wallet for the claim file.
