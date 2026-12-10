# Researcher guide — from a phone

The browser is the control surface. Git stores the protocol and its revisions; a hosted runner executes it. An AI assistant can help, but the protocol must remain usable without that assistant.

## 1. Start a question

Copy `templates/EXPERIMENT.md` into the research repository. A seed question alone is a legitimate contribution; it is not yet a runnable experiment. Identify what an observation could change about your judgment. Choose the smallest informative experiment. Approve the design explicitly before classifying a run as confirmatory. Exploratory runs may proceed under declared budgets without a directional hypothesis.

## 2. Inspect and dispatch

1. Open the repository and review the contract, code diff, input identities and resource bounds. Ask an assistant to identify unsupported claims, changes to measurements and potential data leakage.
2. Select the intended branch/revision. In GitHub's browser Actions page, choose the relevant workflow and **Run workflow** if manual dispatch is enabled and you have permission. Mobile UI availability varies; use the browser if necessary. A dispatch targets a branch or tag, so verify the resolved commit in the receipt. Automatic triggers are also permitted when scoped to relevant changes.
3. Record the run URL. You do not need to keep the phone connected during execution.
4. For a private repository, authenticate, review the compute allowance, and keep evidence private. Do not copy private material to a public repository for convenience.

## 3. Inspect the evidence

Open the completed run summary, then its artifacts or persistent receipt. Determine which stage actually completed. Compare observed values with the declared measurements and check controls and exclusions. Inspect important plots and underlying tables. A successful workflow is not a scientific confirmation; a negative result can be a successful workflow.

If the evidence bundle is too large or inaccessible on a phone, request the specific missing table, provenance record or diagnostic rather than a new scientific conclusion. Do not substitute a model's description for evidence that was never retrieved.

## 4. Adjudicate and iterate

Use `templates/RECEIPT.md`. Record a disposition (exploratory finding, supports stated test, counter-result, inconclusive, or invalid/not executed), what the result does not establish, and a next question. Retain the receipt with the contract version and run reference. Record failures and changes, not only successful attempts. A changed scientific design is a new revision, not a repaired historical result.

The researcher may stop, defer, or decide that a finding is not consequential. Further compute is not the default.

## First practice run

Use a known existing public workflow, for example [ApparentOrigin Phase 1A](https://github.com/PaulTiffany/ApparentOrigin/actions/workflows/phase1-mass.yml). Read its [preregistration](https://github.com/PaulTiffany/ApparentOrigin/blob/main/docs/phase1-preregistration.md) before dispatch. This consumes runner resources and requires permission; do not run it merely to demonstrate the UI. A prior run or committed result can be used for the reading exercise instead.
