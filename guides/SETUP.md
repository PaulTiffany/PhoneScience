# Set up Phone Science on your phone

*Beginner guide · last reviewed 2026-12-10.*

You can read public research without signing in. To run experiments, save your own project or give an assistant access to it, follow the relevant steps below. You do not need Git, Python, a terminal, an API key, or a paid AI subscription just to begin with the browser-only route.

## 1. Create your GitHub account

1. Open your ordinary phone browser (Chrome, Safari or equivalent).
2. Visit [github.com/signup](https://github.com/signup). If you already have a GitHub account, [sign in](https://github.com/login) instead.
3. Follow the sign-up prompts, choose a username you are comfortable sharing publicly, and verify your email. Choose the free account for the introductory exercise; do not purchase an upgrade just to follow this guide.
4. Once signed in, tap your profile picture. Your username identifies your account; write it down. Your password is private.

GitHub Mobile is optional. We use the browser because it exposes more of the controls needed for research. If a button is hidden on a narrow screen, try the browser's Desktop site option or rotate the screen. See [GitHub's account guide](https://docs.github.com/en/get-started/onboarding/getting-started-with-your-github-account).

## 2. Enable two-factor authentication (2FA / MFA)

This is a second way for GitHub to verify that it is really you, even if someone knows your password. It is an important setup step, not a programming task.

GitHub requires 2FA for some accounts and may block new app authorizations until it is enabled. During the Phone Science founding session on December 10, 2026, GitHub required this step when reconnecting ChatGPT. Other assistants that authorize through GitHub may encounter the same requirement. We have not established a separate universal Claude or ChatGPT MFA requirement for every account.

1. Open [GitHub security settings](https://github.com/settings/security) while signed in.
2. Find **Two-factor authentication** and choose the option to enable it.
3. Choose a supported verification method. An authenticator app generates a short code that changes regularly; use a trusted app or password manager that supports this. Text messages may also be available in your country. GitHub's current options may differ by account.
4. If using an authenticator on the same phone, look for GitHub's **setup key** alternative to scanning the QR code. Enter that key in the authenticator app yourself, then enter the generated code on GitHub.
5. Save GitHub's recovery codes securely somewhere you can reach if you lose the phone, such as a secure password manager or an offline copy. Confirm that you saved them. Add a backup method if offered (for example, a passkey or security key).
6. Finish the setup and return to GitHub.

**Never give your password, verification code, recovery codes, authenticator setup key or sign-in QR code to an AI assistant, a collaborator, a repository or a chat.** Complete these steps yourself on the official website. If you lose access, use [GitHub's recovery instructions](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/recovering-your-account-if-you-lose-your-2fa-credentials).

Official instructions: [configure GitHub 2FA](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/configuring-two-factor-authentication) and [mandatory 2FA](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/about-mandatory-two-factor-authentication).

## 3. Choose how you will participate

- **Browser only:** continue directly to the [walkthrough](WALKTHROUGH.md). No AI connection is necessary.
- **With ChatGPT:** sign into your own ChatGPT account and follow section 4.
- **With Claude:** sign into your own Claude account and follow section 5.

The assistant's capabilities depend on the subscription, interface and permissions. Some can only read repository files; others can propose or make changes. Neither account creation nor repository creation implies that an AI can run workflows or publish files. Use the browser for any unsupported action. Never buy a subscription simply because an assistant suggests it; first verify what is needed.

## 4. Connect GitHub to ChatGPT (optional)

1. Open ChatGPT and its Settings. Select **Plugins**, then GitHub (some interfaces may use Apps or Connectors).
2. Choose Connect and follow the GitHub authorization page. Confirm the correct GitHub username. If GitHub asks for MFA, complete it yourself using step 2.
3. Select the repository or repositories you want to authorize. Start with your practice repository rather than granting access to every project. Do not authorize a private project unless its owner permits it.
4. Return to ChatGPT. If GitHub is not available in your current chat, check the supported mode or use the browser-only path. The integration may take a little time to appear.
5. Test with: “Read README.md in my GitHub repository USERNAME/PhoneScience. Tell me its title and link to the file. Do not change anything.” Replace USERNAME with your GitHub name after creating your practice copy in the walkthrough. If you have not made that copy yet, you can simply read the public original in your browser.

If it claims to have read a file, ask for the exact repository and path and a link; compare it with the actual file. Do not assume that a plausible summary demonstrates live access.

OpenAI's [GitHub connection guide](https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt) describes read access in ordinary ChatGPT; write capabilities differ by product surface. Codex or other supported workflows may offer additional operations. This project has observed successful file writes in a connected chat, but that is not a promise of the same capability for every user.

Optional additional account security: [ChatGPT MFA](https://help.openai.com/en/articles/7967234-managing-multi-factor-authentication-mfa).

## 5. Connect GitHub to Claude (optional)

In a supported Claude chat, open the **+** menu and select **Add from GitHub**. Alternatively, use the GitHub connector in the account's connector settings or a supported project. Follow GitHub's sign-in and authorization prompts. Select only the repositories you intend to use. Paste the URL of your practice repository, add it, and ask Claude to explain README.md without changing it.

Claude's ordinary chat integration primarily supplies repository context. Do not assume that it can commit files or run Actions; use the browser when needed. Claude Code is a different product surface and is not required for this introduction.

See [Claude's GitHub integration guide](https://support.claude.com/en/articles/10167454-use-the-github-integration) and [connector guide](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities). This route is documented from provider instructions, not an independently tested Claude account setup.

## 6. If the connection fails

| What you see | What to try |
| --- | --- |
| GitHub asks for a second verification | Complete step 2 on GitHub, not in chat. |
| Assistant cannot find a repository | Check spelling, account, repository access and [installed GitHub apps](https://github.com/settings/installations). |
| Even public files fail to load | Open the file in your browser; test a known public repository. Reconnect the assistant if necessary; a connector error is not proof of missing data. |
| Assistant can read but not write | Use GitHub's browser editor or ask an authorized maintainer to apply a reviewed draft. |
| Assistant asks for a secret or code | Do not share it. Use the official sign-in or account settings page. |

To reconnect ChatGPT, open its GitHub plugin settings, disconnect and connect again if needed, then select authorized repositories. For Claude, use the relevant connector settings. Revoking one integration need not remove your GitHub files.

Before connecting sensitive or private research, review both providers' data-use settings, repository permissions and collaboration agreements. Public GitHub content can be visible to anyone. Do not store personal records or confidential research in public repositories.

**Setup is complete when you can sign into GitHub and open a known repository.** The AI connection is an optional additional test. Continue to [your first walkthrough](WALKTHROUGH.md).
