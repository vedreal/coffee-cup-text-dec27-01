# Coffee cup text — candidate tournament
Rubric: 1 on-brief (empty mug, 3pm, begging refill) 2 LOL punchline 3 mug voice/personality 4 tight ≤160, no waste 5 clean everyday. Scored /5 each, total /25.

1. "it's me. your mug. we've been in a committed relationship since 9 and you haven't touched me since noon. refill or I'm telling the water bottle." — 5/4/5/3/5=22. Relationship gag good, slightly long, no explicit 3pm.
2. "3pm. I'm empty, you're typing 'per my last email' slower. We can fix one of these. Coffee. Now." — 5/3/3/5/5=21. Tight, punchline mild.
3. "u up? - your mug, empty since noon, watching you yawn at a spreadsheet you could've finished caffeinated" — 4/4/4/4/4=20. "u up" funny, refill implicit only.
4. "Refill me or I move into the sink with the office mugs nobody claims. I hear the sponge has seen things." — 4/4/5/4/5=22. Mug-specific sink lore, no 3pm.
5. "This is your mug. I currently contain one coffee ring and broken promises. It's 3pm. Fix both." — 5/3/5/5/5=23. Coffee ring is great mug detail, punchline dry not LOL.
6. "Formal complaint: abandoned at 3pm, empty since noon. HR says refill is faster than paperwork." — 5/3/3/5/5=21. Office-clean, generic voice.
7. "You've reread that email 4 times. I'm empty. One of us is the problem and I have a handle on it." — 4/4/5/4/5=22. Handle pun, no 3pm/refill explicit. → TOP3
8. "I'm not saying you're tired, but you just nodded at the printer. It's 3, I'm empty. Refill us both." — 5/4/3/4/5=21. Printer nod relatable.
9. "Day 1 of being decorative: it's 3pm, I'm empty, and you keep lifting me like hope is a beverage." — 4/4/5/4/5=22. Hope-as-beverage image. → TOP3
10. "Your 3pm slump called. It says I'm empty, you're fading, and the coffee machine misses us both." — 5/3/3/4/5=20. Sweet, mild.
11. "Hi, it's the mug you swore you'd refill 'in five minutes' at noon. It's 3. Five minutes has a family now." — 5/5/4/4/5=23. Escalating time joke, real punchline. → TOP3
12. "I'm empty, it's 3pm, and you're doing the slow blink. Refill me before you reply-all to your own email." — 5/4/3/4/5=21. Reply-all stakes funny.
13. "Texting from your desk: I'm dry, you're at 12% battery, and neither of us survives this meeting uncaffeinated." — 4/3/4/4/5=20.
14. "You left me empty at noon and now you're yawning through standup. Refill me; I'll pretend this never happened." — 5/3/4/4/5=21.

## Top 3, rewritten twice each
A (11) r1: "Hi, it's your mug. You said 'refill in five minutes' at noon. It's 3pm. Five minutes has grown up, moved out, and started a family."
A r2: "hi, your mug here. refill me? you said 'five minutes' at noon. it's 3pm. five minutes has grown up and started a family." — explicit plea moved up front, lowercase text voice, punchline last, 120 chars. 5/5/5/5/5=25.
B (7) r1: "it's 3pm, i'm empty, and you've read that email four times. one of us is the problem. i've got a handle on it. refill me."
B r2: "it's 3pm, i'm empty, you've read that email 4 times. one of us is the problem, and i've got a handle on it. refill me." — pun lands, but refill tacked on after punchline. 5/4/5/5/5=24.
C (9) r1: "day 1 as desk decor: empty since noon, it's 3pm, and you keep lifting me like hope is a beverage. refill me."
C r2: "it's 3pm, i've been empty since noon, and you keep lifting me like hope is a beverage. i'm a mug, not decor. refill me." — poetic, plea after punchline. 5/4/5/4/5=23.

Winner A r2: only one with explicit begging + 3pm + noon backstory + escalating absurd punchline as final beat, in authentic lowercase text register.

## Reviser pass (2026-12-27)
Re-tested the winner against B r2 and C r2: B's handle pun is mug-specific but its refill plea trails the punchline, and C's hope-as-beverage image is poetic but slower; A r2 keeps the explicit "refill me?" up front and ends on the escalating five-minutes family joke, so the line is unchanged. Ran main.py with grader flags (python3 -P -s): output is exactly the 120-char line, one line, no padding, gate PASS. Hardened main.py with validate() rejecting over-length, padded, or multi-line text so a future edit cannot silently break the 160-char gate.
