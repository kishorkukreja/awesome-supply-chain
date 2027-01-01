# Contributing

Thanks for helping build this list. This page covers how to open a pull request that can be merged without a long back and forth. [VISION.md](./VISION.md) says what belongs here. If the two ever disagree, VISION.md wins.

## Before you start

1. Read [What belongs](./VISION.md#what-belongs) and [What does not belong](./VISION.md#what-does-not-belong). Paid products, and repositories that only work through your own hosted service, are not accepted.
2. Search the list and the open pull requests for something similar. If an entry already does the job, be ready to say what yours does better or differently.
3. Not sure it fits, or adding a bot or agent? [Open an issue](https://github.com/kishorkukreja/awesome-supply-chain/issues/new) first.

## Add an entry

1. Fork the repository and create a branch from the latest `main`.
2. Add one entry to the right page. The table in [VISION.md](./VISION.md#what-belongs) says which one. For a skill, also read [skills/README.md](./skills/README.md).
3. Follow the format of the entries around it. In `implementations/README.md`, an entry looks like this:

   ```markdown
   ### project-name (github-username)

   **Description**: What it does, in a few factual sentences, with the license.
   - **GitHub**: https://github.com/github-username/project-name
   - **Topics**:
     - The supply chain task it helps with
   - **Technologies**: Python, PostgreSQL
   ```

4. Open the pull request and fill in the template: the "If you are adding an entry" section and the checklist. An automatic check fails if an answer or a checkbox is missing. To fix it, edit the description, and the check runs again.

To fix something already in the list, follow the same steps and fill in the "If you are changing something already here" section instead.

## Common mistakes

These are the most frequent reasons a pull request has been sent back.

| Mistake | What to do instead |
| --- | --- |
| **No official source or date.** The entry covers tariffs, taxes, freight classes or regulations but doesn't show where the rules come from. | Link the official source, such as the government page, and give the date you last checked it. Say that the entry is not legal, tax or customs advice. |
| **Undisclosed connection.** The submitter built the project, or works for the company behind it, and doesn't say so. | Say so in the pull request. Submitting your own work is fine. |
| **Merge conflict.** Another entry was added in the same place. | Update your branch from `main` and keep the existing entries as well as yours. |
| **Wrong or old figures.** Rates or classes don't match the current official ones. | Check every figure against the official source before you submit. If rates change by quarter or year, say which period they cover. |
| **Claims that don't match the project.** The entry mentions a feature or a count that the repository doesn't show, or leaves out that the project is an early version or an unchecked draft. | Describe what is in the repository today, including its limits. |
| **Links to a sales page.** A "Guide" or "Hosted" link opens a page that mainly sells services. | Link the repository or dataset first. A second link to a working tool or demo is fine. |

## After you open it

The maintainer reviews each pull request and may ask for changes in a comment. Push fixes to the same branch, then reply to say they are ready. Meeting the rules does not guarantee a place in the list.
