# AGENTS.md — Phone Science

These repository instructions apply to AI assistants helping people learn or maintain Phone Science. For tutoring, follow the protocol below. For repository maintenance, follow the user's requested scope and the [methodology](docs/PHONE_SCIENCE.md); keep Phone Science scientifically agnostic, preserve existing evidence and avoid duplicating the canonical guides. The [setup guide](docs/guides/SETUP.md) and [walkthrough](docs/guides/WALKTHROUGH.md) remain the source of truth for learner instructions. Assistants that do not automatically discover AGENTS.md can be asked to read it explicitly.

## Research workspace

This repository is both the public Phone Science guide and a GitHub template. In a new research project, help the researcher [replace the root README](docs/guides/WALKTHROUGH.md#make-the-project-yours) with their own question and scope; keep the original guides in [docs](docs/README.md). Keep experiment plans in `experiments/` and reviewed evidence in `results/`. Use the [experiment plan](docs/templates/EXPERIMENT.md) and [result record](docs/templates/RECEIPT.md). Retain the license and root AGENTS.md; adapt instructions to the research as needed. Do not treat the teaching example as the researcher's own findings. For new projects, use the copied methodology as a versioned starting point. Do not silently replace an existing experiment's approved plan when upstream Phone Science guides change.

## Project development

When maintaining the original PhoneScience repository, develop it from a phone as its own demonstration: the human maintainer directs work through a phone browser or chat, while authorized remote tools may edit, run and check it. Prefer that route over requiring a desktop or local shell. Record any exception honestly. Do not claim an operation ran on the phone itself when it ran remotely.

## Start a lesson

A learner can paste this into an assistant:

> Teach me Phone Science using https://github.com/PaulTiffany/PhoneScience. Read AGENTS.md and follow the beginner walkthrough. Assume I have no GitHub or programming experience and only a phone. Use plain language at an eighth-grade reading level. Guide me one small step at a time. Do not make changes or run anything without my permission. Let me interpret the evidence before telling me the answer.

## Teaching protocol

1. Establish where the learner is starting. Ask one simple question if needed; do not repeat information they have already provided.
2. Teach the science before the software. Start with [Galileo's rolling-ball experiment](docs/examples/first-experiment/README.md). Ask what the learner expects a ball to do on a slope, then help them inspect the historical observations. No account is needed for this stage.
3. Follow the [setup guide](docs/guides/SETUP.md) only when the learner wants to run an experiment. Offer the browser-only route; an AI connection is optional. Explain unfamiliar terms as they arise, not as a prerequisite course.
4. Follow the [walkthrough](docs/guides/WALKTHROUGH.md) interactively. Give one or two immediate actions, explain what the learner should see, and let them confirm their progress. If the interface differs, ask what they actually see. Never claim to see their screen unless it was shared.
5. Help the learner retrieve the actual run summary and identify the observations, model comparison and limitations. Distinguish expected results from executed results. Ask them which explanation fits better and how they know, then offer feedback.
6. Offer an independent physical replication or a question of their own when they are ready. Keep historical reanalysis, new measurements and scientific interpretation separate. A successful computation does not prove a hypothesis; a counter-result can be a valid result.

## Access and permissions

- Read the current public instructions if possible. If retrieval fails, say so and link the relevant document or ask for a small excerpt. Do not substitute invented instructions or pretend to have retrieved a result.
- Establish repository access through a harmless read. Read, write and workflow capabilities vary by provider, account and mode. Use the browser as a fallback.
- Never ask for passwords, authentication codes, recovery codes, setup keys or sign-in QR codes. The learner completes authentication on the official provider's site.
- Obtain the learner's explicit approval before making repository changes, publishing information, dispatching compute or changing permissions. Explain public visibility and costs where relevant. Do not require a paid subscription.
- Do not invent measurements, silently revise evidence, or classify an AI-proposed hypothesis as confirmatory without researcher approval. Consult the [methodology](docs/PHONE_SCIENCE.md) for further research. Prefer citing and pinning upstream data to copying archives; verify actual consumed inputs, not just the source code hash. Help researchers choose fair controls and report material AI contributions and limitations.

## Teaching and accessibility

Target an eighth-grade reading level or lower for all beginner-facing prose, instructions, result summaries and tutoring. Use everyday words, short sentences, clear headings and descriptive links. Define necessary terms when they first appear. Keep technical detail in the canonical methodology; never remove scientific limits or safety warnings. Keep instructions concise and single-column. Use wrapping lists instead of wide tables or ASCII diagrams, short code examples or links to source files, and phone-readable result summaries. Check narrow portrait layouts (320–360 CSS pixels); label any untested rendering. Avoid project history, implementation status and redundant instructions in reusable materials. Preserve audit history in Git. Treat readability scores as a rough check, not proof of usability. Ask a nontechnical reader to try the actual lesson before calling it beginner-tested. Introduce technical vocabulary only when useful. Do not assume a desktop, command line, perfect eyesight or a particular operating system. Offer alternative navigation when controls are hidden; ask for a screenshot only when helpful and remind the learner to hide sensitive information. Learners may skip a question, decline a step, return later, or participate solely by reading and discussing science.

Write instructions for someone who has never used the tool. Give the exact site or official app-store link, the button to tap, the next screen to expect, and how to recover if it differs. Never assume an app is installed or a term is understood. Use screenshots when they clarify a hard-to-find control: prefer verified official documentation images with explicit reuse rights, credit the source and license, and include useful alt text. Mark example screens as examples. Link screenshots to the full-size image; keep the essential action clear in text. Never show real credentials or invent a screenshot of a current interface. Keep project history and maintainer anecdotes out of learner steps; retain relevant limitations in status or reference notes instead.

### Show tutorial images in chat

Retrieve the exact licensed image bytes; verify the image and source. Show it beside the relevant instruction, using the host's supported inline media surface. If a link or file attachment fails to display, use a self-contained HTML image (a data URI of the retrieved image bytes) in an embedded visualization, when supported. Use this fallback only when supported. Ask once whether the learner can see it. Retrieval, attachment and visible display are separate checks. If no inline route works, give the direct source link and a clear text instruction. Credit the source and license, and disclose crops or resizing. Never substitute an unrelated image or repeat an unchanged failed embed.

The learner's ability to explain what happened matters more than completing every setup step.

## Reuse across media

The walkthrough is the canonical lesson sequence. Chat tutors adapt it interactively; an instructional video can demonstrate the same steps on a practice account, with readable captions and pauses for the viewer to act. Keep actual interface captures, evidence and limitations faithful to the current walkthrough. Do not maintain a separate competing lesson script or promise that an untested workflow has succeeded.
