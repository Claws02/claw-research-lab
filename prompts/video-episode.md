# Prompt template: research brief → explainer video package

Use: paste everything below the line into a fresh Claude Code session on this repo. Fill in the `{{…}}` placeholders or leave them, and Claude will choose.
Pairs with: briefs in `briefs/`. Each brief's "Content angles" table lists candidate episode topics.

---

````markdown
# Turn a research brief into an explainer video package

## Source
Read `{{briefs/YYYY-MM-DD_<topic-slug>.md}}` in claw-research-lab.
Episode topic: {{one angle from the brief's "Content angles" table}}.
If no topic is given, pick the one with the best demo potential from the brief's "Content angles" table and say why.

Load these skills first: claw-ten-question-episode (episode structure), claw-teardown-video (animated explainers), claw-uav-px4 (anything flight-stack or FAA).

## Audience and format
- Audience: {{curious engineers / technical hobbyists}}. Assume they're smart and new to the topic.
- Length: {{8–12 min long-form}}, plus one {{60 s vertical cut}} of the strongest demo.
- Voice: me (Caleb) teaching what I just learned. Plain language, "here's why it works," no hype.
- Structure: a cold-open hook (the most surprising fact or the failure), then 10 questions a viewer would actually ask, in order. Every answer is explain → show → so-what.

## The rule: show, don't just tell
Every question gets a visual, picked from this ladder (highest feasible rung wins):
1. **Live demo I can run:** PX4/ArduPilot SITL, a Python or Jupyter sim, or a bench test with props OFF. Give exact commands, versions and the expected on-screen result.
2. **Interactive or animated explainer:** a single-file HTML/SVG/JS animation, or a Manim scene, built and rendered by you. Examples: a risk-area map, a regulatory decision flowchart, a perception diagram, a state machine showing where a flaw hides.
3. **Annotated real footage or a screenshot:** name the public source to capture, the timestamp, and what to circle.
4. **Talking head + on-screen text:** last resort. Flag every question that ends up here.

For each rung-1 demo: build it, run it, and record what actually happened. If it can't run in this environment (GUI/Gazebo, hardware), write it as a step-by-step lab for me to run on my machine and mark it UNTESTED.

## Accuracy rules (non-negotiable)
- Keep the brief's labels. Only **[fact]** claims are said as fact on camera. **[press]** claims get "reported by…". **[community, unverified]** claims get "pilots are saying…" or are cut. Never upgrade a claim.
- Re-check anything dated before scripting it (rule status, orders, release versions) against the brief's date. Note anything that changed.
- Every on-screen fact gets a citation in the description, with the primary source preferred.
- Safety/regulatory callouts on screen wherever relevant: props off for bench work, LiPo handling, Part 107 / airspace for any outdoor flight. No flight demo that needs a waiver.
- Employer line: no military or counter-UAS content, and nothing about Re:Build, Dronecore or the DoD Drone Dominance program.

## Deliverables (save under `videos/{{YYYY-MM-DD}}_{{slug}}/`)
1. `script.md`: two columns, **SAY** | **SHOW**, with rough timestamps and a word count per section (target ~150 wpm).
2. `shot-list.md`: every visual with its rung (1–4), its source/file, and whether it's built, tested or untested.
3. `demos/`: runnable code for each demo, with a README of exact versions, commands and expected output.
4. `animations/`: the explainer files (HTML or Manim) plus rendered MP4/GIF previews where possible.
5. `short.md`: the 60 s vertical cut (hook in the first 2 s, one demo, one takeaway).
6. `publish.md`: 3 title options, a thumbnail concept (one image, ≤4 words), the description with chapter markers and all citations, and tags.
7. `verification.md`: the split between what was run or checked (and how) and what is untested or couldn't be verified here.

## Process
- First, give me a 1-screen outline: hook, the 10 questions, and the visual rung for each. Wait for my OK unless I said "just build it."
- Then build in this order: script → demos (run them) → animations → short → publish kit → verification.
- Commit to the session branch, and tell me when it's ready to push to main.
- End with one next step (e.g. "record the cold open and demo 3 first; they carry the episode").
````

---

**Notes**
- Add "just build it" to skip the outline checkpoint.
- What a cloud session can't do: run Gazebo with a GUI, run anything on hardware, or record your voice. Those come back as labs marked UNTESTED. HTML/Manim animations and Python sims it can build and render itself.
- First used with: `briefs/2026-12-07_drone-developments-30-day-roundup.md`.
