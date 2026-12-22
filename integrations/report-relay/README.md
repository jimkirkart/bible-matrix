# Setting up reader reports

On a computer, a right-click on the website opens a menu with three choices: **Report a text issue**, **Report a website bug** and **Request a feature**. The reader needs no account. The website sends the report to a Google Form, and a script in the form owner's Google account opens a GitHub issue in [jimkirkart/bible-matrix](https://github.com/jimkirkart/bible-matrix/issues). All parts are free of charge.

The setup is done once, on a computer, and has four parts. The script creates the Google Form by itself.

## 1. Create the GitHub key

1. Sign in to GitHub and open [this page for a new key](https://github.com/settings/personal-access-tokens/new?name=bible-matrix-reports&expires_in=none&issues=write). It can also be reached through Settings > Developer settings > Personal access tokens > Fine-grained tokens > Generate new token.
2. **Token name:** `bible-matrix-reports`.
3. **Expiration:** No expiration. With an expiry date, reports stop reaching GitHub on that date until the key is replaced.
4. **Repository access:** choose **Only select repositories**, then `bible-matrix`.
5. **Permissions:** under repository permissions, **Issues** must be set to **Read and write**. Add no other permission. GitHub adds "Metadata: Read-only" by itself.
6. Select **Generate token** and copy the key, which begins with `github_pat_`. GitHub shows it only once.

The key allows its holder to do one thing: read and write issues in this repository. Do not put it in a file of the website, in a message or in an issue.

## 2. Create the script

1. Open [script.google.com](https://script.google.com/) with the Google account that will hold the reports, and select **New project**.
2. Delete the few lines in the editor. Paste the whole text of [`Code.gs`](Code.gs) and save with Ctrl + S.
3. Select the gear (**Project Settings**) at the left. At the bottom, under **Script properties**, select **Add script property**.
4. Enter `GITHUB_TOKEN` as the property and the key from part 1 as the value. Select **Save script properties**.

## 3. Run the setup

1. Select **Editor** (`< >`) at the left. In the toolbar above the text, choose **setUp** in the list of functions, then select **Run**.
2. Google asks for permission. Select **Review permissions** and the account. Google warns that it has not verified the app, because the script is private: select **Advanced**, then **Go to … (unsafe)**, then **Allow**.
3. The execution log appears below the text. It prints the new contents of `site/assets/js/report-config.js`, beginning with `window.REPORT_FORM`.
4. If the log ends with "Setup is complete", continue with part 4. If it says "ONE STEP REMAINS", open the address it prints, set the form's responders to **Anyone with the link**, and run **setUp** again.

## 4. Connect the website

Replace the whole text of `site/assets/js/report-config.js` with the text from the log. These values are public addresses and contain no secret. The connection works once the change is on the website.

To test it, right-click a verse, send a report, and look for it in the [issue list](https://github.com/jimkirkart/bible-matrix/issues). It normally arrives within a minute.

## What happens to a report

- Each issue has a label for its kind (`text`, `bug` or `enhancement`) and the label `public report`, because the sender is unknown and the content is unverified.
- The reader's words appear exactly as typed. Links, images, formatting and notifications to GitHub users are switched off.
- At most 10 reports in an hour and 40 in a day open issues. One further issue announces that the limit was exceeded. A repeated copy of a recent report opens no second issue. The limits are the two `MAX_PER_…` lines in `Code.gs`.
- Every report, including those beyond the limit, stays in the Google Form "Holy Bible matrix: reader reports", under **Responses**.
- If GitHub refuses a report, for example because the key has expired, the report waits in the form and is sent with the next one. To send waiting reports at once, run **onReport** in the script editor. Google sends the script's owner an email when a run fails.

To stop all reports, open the Google Form and stop accepting responses. To remove the menu, delete the last two lines of `site/assets/js/site.js`.
