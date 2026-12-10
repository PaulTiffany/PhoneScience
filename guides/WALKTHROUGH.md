# Your first Phone Science walkthrough

*No programming or prior GitHub knowledge required.* Start in your phone browser. You can do any one of these exercises; the first needs no account.

## 1. Read a real result (no account required)

1. Open [Galileo's rolling-ball experiment](../examples/first-experiment/README.md).
2. Read the historical numbers. At the first time interval the ball traveled 33 points; after two intervals it traveled 130. Is that closer to twice or four times the first distance?
3. Imagine a ball rolling down a gentle slope. Does it travel at the same speed throughout, or accelerate?
4. Read the sources and the note about the corrected final measurement. These are historical observations as transcribed by later authors, not measurements collected by this project.

If using an assistant, ask: “Explain Galileo's experiment in everyday language. Use the recorded numbers, identify the two explanations being tested, and distinguish what the data show from what is assumed.”

You have just practiced reading historical scientific evidence. No account is needed.

## 2. Run the practice experiment

### A. Make your own copy (once)

1. Complete the [account and security setup](SETUP.md). You do not need to connect an AI assistant.
2. Open [PhoneScience](https://github.com/PaulTiffany/PhoneScience) while signed into GitHub.
3. Find **Fork** near the top. A fork is your own copy of the project. If the button is hidden, use your phone browser's desktop site setting. Choose your own account as the owner, keep the name PhoneScience, and create the fork. If you already have a repository with that name, choose a different name and use it throughout the guide.
4. Confirm that the page now says YOUR-USERNAME/PhoneScience, not PaulTiffany/PhoneScience. You can make changes in your copy without changing the original.

This is a public practice project. Do not add personal or confidential data to it. The experiment uses a small transcription of Galileo's historical observations and does not need any API key or paid data.

### B. Tell the remote computer to run

1. In your copy, open the **Actions** tab near the top. This is where GitHub lists tasks executed by its remote computers.
2. GitHub may initially disable workflows in forks. If it displays a prompt to enable workflows, read it and enable them only if you are using this reviewed practice copy.
3. Select **First Phone Science experiment** in the list of workflows.
4. Open **Run workflow**, select the default branch (usually main), leave the optional distances field blank to use Galileo's numbers, then confirm the run. If the button is absent, check that you are in your own fork, workflows are enabled, and the workflow exists on the default branch. See [GitHub's manual run instructions](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow).
5. A new run appears in the list. Open it. GitHub will show whether it is queued, in progress or finished. You may close the browser and return later. No need to keep your AI chat open.

This workflow runs only when requested, has a five-minute timeout, and requires no special hardware. Standard GitHub-hosted runners for public repositories are ordinarily free; verify your account's billing settings if using a private repository or nonstandard runner. Do not enable paid compute for this lesson.

### C. Read the result

1. Open the completed run and look for its summary. The table compares the recorded distances with two fitted explanations: steady speed and increasing speed. Look at the typical errors; smaller means closer to these observations.
2. If available, open or download **first-experiment-evidence** in the Artifacts section. The artifact is a small ZIP containing a readable summary, a structured results file and a SHA-256 checksum list. On your phone, open the ZIP in your Files app if needed; the run summary is sufficient for the introductory reading exercise.
3. Record the run's page link and answer: “Which explanation fits the recorded distances better, and how do you know?”
4. If the run fails, inspect the failed step or ask an assistant to explain the diagnostic. Do not claim the expected table was measured if it was never produced.

The historical analysis is not a newly performed physical experiment. For an independent household replication, follow the [ball-and-ramp instructions](../examples/first-experiment/README.md#3-optional-perform-the-experiment-yourself). The same workflow accepts your own measured distances at equal time intervals. Leave the field blank if you have not collected measurements. Its purpose is to learn how to separate the question, procedure, evidence and judgment. The [experiment description](../examples/first-experiment/README.md) explains the expected result. The first hosted execution has not yet been independently verified by the project maintainer at the time this guide was written.

Artifacts are temporary (14 days for this example); retain important evidence separately if you want to refer to it later. See [GitHub artifact instructions](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts).

### D. Optional: ask your AI to help

After connecting your practice repository in the [setup guide](SETUP.md), try:

> Open my repository YOUR-USERNAME/PhoneScience. Explain examples/first-experiment/README.md in everyday language. Read my run summary if you have access; otherwise tell me what you cannot retrieve. Do not modify anything. Which explanation better fits the observations, and what does that establish?

If the assistant cannot access the run, paste the non-sensitive summary text or show a screenshot with credentials hidden. Never paste sign-in codes or recovery secrets.

## 3. Contribute an idea

You do not need to write code. Think of a question where different observations might change your mind.

1. In the original [PhoneScience repository](https://github.com/PaulTiffany/PhoneScience), open **Issues** and choose **New issue** if available. (You need a GitHub account; the project may limit issue creation.)
2. Give your question a short title. Write what interests you, what observations you would need, and what result might change your opinion. You may leave details unresolved.
3. Review for personal or confidential information, then submit it if you want the question public. If not, keep the question in a private note and discuss it with your collaborator.
4. A maintainer or AI assistant can help transform your idea into an [experiment contract](../templates/EXPERIMENT.md). Review any proposed measures, controls and thresholds before approving a confirmatory experiment. No need to approve a proposal you do not understand.

The goal is meaningful participation, not learning to type commands. If you want to continue, the [researcher guide](RESEARCHER.md) explains how to move from a question to a reproducible research finding.

## If you get stuck

| Symptom | Next step |
| --- | --- |
| Can't find Fork or Actions | Use your phone browser's desktop site option. |
| Can't find Run workflow | Check your own fork, enable Actions if needed, and select the workflow name. |
| GitHub asks for verification | Complete the official sign-in prompt yourself. See [setup](SETUP.md). |
| A run has a red X | Read the failed stage; this is not automatically a scientific counter-result. |
| Artifact is missing | Check run status, sign in, and check whether retention expired. |
| Assistant can't see files | Check the authorized repository and use the browser as a fallback. |

You are free to stop at any stage. Reading, questioning and reviewing evidence are already worthwhile contributions.
