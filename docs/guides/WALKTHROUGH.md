# Your first Phone Science lesson

You can follow these steps with a phone. No coding skills are needed. You can do any of the three parts on its own.

## 1. Read a real result (no account required)

1. Open [Galileo's rolling-ball experiment](../examples/first-experiment/README.md).
2. Look at the numbers. After one tick of time, the ball went 33 points. After two ticks, it went 130 points.
3. Is 130 closer to twice 33 or four times 33? What does that tell you about the ball's speed?
4. Read the note about where the numbers came from. We did not measure them ourselves.

Ask your AI, if you use one: “Explain Galileo's experiment in simple words. Help me understand the numbers.”

No account is needed for this part.

## 2. Run the practice experiment

### A. Make your own copy (once)

1. Follow [steps 1 and 2 of the setup guide](SETUP.md) to get a GitHub account.
2. Open [Create a project from PhoneScience](https://github.com/PaulTiffany/PhoneScience/generate). Or open [PhoneScience](https://github.com/PaulTiffany/PhoneScience) and tap **Use this template**, then **Create a new repository**.
3. Choose your own account under **Owner**. Give your project a name, such as MyScience. Leave **Include all branches** unchecked.
4. Choose **Public** for this free practice lesson, or **Private** if you want to restrict access. Private projects may have limits on free computer time. Keep private information out of public projects.
5. Tap **Create repository** (or the create button on your screen). Check that the page shows your username and the project name you chose.

You now have an independent project. You can change its top-level README to describe your own research. The lessons stay in the docs folder. Your own test plans go in experiments, and your results go in results.

More help: [GitHub's template guide](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template).

### B. Start the test

1. In your copy, tap the **Actions** tab. This is where GitHub runs tests on its computers.

![The Actions tab next to Code, Issues, Pull requests and Discussions, outlined in orange.](https://docs.github.com/assets/cb-12958/images/help/repository/actions-tab-global-nav-update.png)

*Example screen from [GitHub Docs: Run a workflow](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).*

2. If GitHub asks you to enable workflows, read the message. Enable them if you are ready to run the lesson.
3. Choose **First Phone Science experiment**.
4. Tap **Run workflow**. Keep the default branch, usually called main. Leave the distances box empty to use Galileo's numbers. Tap the button to start.

![The Run workflow button above a list of runs, outlined in orange.](https://docs.github.com/assets/cb-52943/images/help/actions/actions-workflow-dispatch.png)

*Example screen from [GitHub Docs: Run a workflow](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Your workflow has a different name.*

5. A new run should show up. Tap it to see its progress. You can close your browser and come back later.

The test has a five-minute time limit. It does not need any paid data. Standard GitHub computers are usually free to use for public projects. Check your account's billing settings before using a private project or a paid computer. Do not turn on paid compute for this lesson.

Can't find the button? Check that you are in your own copy and that Actions is enabled. See [GitHub's run guide](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow).

### C. Read the results

1. Open your finished run. Find its summary.
2. Look at the table. It shows the recorded distances and two guesses for how the ball moves: steady speed and constant acceleration (speed that grows at a steady rate).
3. Find the error for each guess. A smaller error means the guess is closer to the recorded numbers.
4. Which guess fits better? How do you know? Save the link to your run and write down your answer.

If the run fails, read the message for the step that failed. An AI can help explain it. Do not claim you got a result if the test did not finish.

You can also download **first-experiment-evidence** under Artifacts. An artifact is a file made by the test. This one is a small ZIP file. Open it in your phone's Files app to see the summary and data. It also holds codes called checksums, which help check that the files did not change. GitHub keeps this file for 14 days. Save a copy if you need it later.

More help: [Download a result file](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts).

### D. Try your own measurements (optional)

[Roll a ball down a ramp at home](../examples/first-experiment/README.md#3-optional-perform-the-experiment-yourself). Enter your own measured distances in the workflow, along with the time between each reading. Run it again. Leave the distances box empty only if you want to use Galileo's data.

Studying old numbers is not the same as doing the physical test yourself. Both can teach you something.

### E. Learn with your AI (optional)

Follow the [setup guide](SETUP.md) to link your project. Then try:

> Open my PhoneScience project. Help me read the results of my run. Tell me what you can see and what you cannot see. Ask me what I think the results mean.

You can paste the summary or a screenshot if the AI cannot find it. Hide any private information. Never share sign-in or recovery codes.

## 3. Contribute an idea

You can ask a science question without writing code. Think of a question where a test could change your mind.

1. Open the original [PhoneScience project](https://github.com/PaulTiffany/PhoneScience) and sign in.
2. Tap **Issues**, then **New issue**, if you see those buttons. This is like leaving a note for the project team.
3. Give your idea a short title. Say what you want to find out and what might change your mind.
4. Check that you have not shared anything private. Send the note only if you want it to be public.

If you prefer, keep the question in your own notes. A teammate or an AI can help you write a [plan for a test](../templates/EXPERIMENT.md). You should understand the plan before you approve it.

## If you get stuck

| Problem | What to try |
| --- | --- |
| Can't find Use this template or Actions. | Try Desktop site in your browser. |
| Can't find Run workflow. | Check your own copy and enable Actions if needed. |
| GitHub asks for a code. | See the [setup guide](SETUP.md). |
| The run has a red X. | Read the failed step. It does not mean your science idea was wrong. |
| Can't download the result. | Sign in and check whether the file is still available. |
| AI can't see a file. | Open it in your browser or check its access. |

You can stop at any point. Asking a good question and reading the evidence are part of science, too.
