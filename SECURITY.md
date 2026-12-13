# Security policy

Thank you for helping keep CtrlF-Droid and the Ctrl apps safe.

## Reporting a problem

**Please don't report security problems in a public issue.** Report them privately instead:

- **A problem with this repo** (the update workflow, the APK checks, the repo signing, the landing page): go to the [Security tab](https://github.com/VoidedKN0X/CtrlF-Droid/security) of this repo and click **Report a vulnerability**.
- **A problem in one of the apps:** use the **Security** tab of that app's repo instead. Each app's README links to it.

Describe what you found and how to reproduce it. Only the maintainer can see the report. I'll reply as soon as I can, work on a fix, and credit you in the changelog if you'd like.

## What counts

- A way to get an APK into this repo that wasn't signed with that app's own release key, or that comes from a different repo
- A way to publish a repo index that isn't signed with the CtrlF-Droid key
- The repo signing key or any app's signing key leaking through the workflow or its logs
- Anything on the landing page that could send people to the wrong repo or the wrong app

## How the repo is protected

- Every app is pinned to the SHA-256 fingerprint of its release signing certificate in `metadata/<package>.yml` (`AllowedAPKSigningKeys`). Before anything is signed, every APK is checked with Google's `apksigner`, and a self-test makes sure forged APKs are rejected. If any check fails, nothing is published and the current repo stays live.
- An app can't quietly drop out of the repo. A failed download is retried and then stops the run, and before anything is published the new set of apps is compared with the repo that is live: if an app that is still in `apps.txt` would be missing, nothing is published and the current repo stays live. The live index is only read as a list of app names for this comparison; nothing from it is published.
- The repo index is signed by the official F-Droid tools with the CtrlF-Droid key, which only exists in GitHub Actions secrets (in an environment that only the `main` branch can use) and is deleted from the runner straight after signing. Its SHA-256 fingerprint is `CC7C475EAC66B2B0A1214A3F8CA534F85A3CFC49CC2A148B151D6A7BD1A36F29`; the update workflow is pinned to it and stops before signing if the key has any other fingerprint, and the check after publishing checks the live repo against it.
- Workflows use pinned actions and the least permissions they need. The icon workflow reads and renders the app repos' launcher icons in a job with no token rights at all, and nothing from those repos is run; a separate job that may push only checks and commits the resulting 512x512 PNGs.
- Every download is also checked against the SHA-256 GitHub lists for the release file, and older versions kept for rollback go through the same checks as the latest. After publishing, the live repo is downloaded and checked the way a store app would (signature, fingerprint, every app and every listed file).
- A mirror only serves a copy of the signed files. The mirror sync script checks the index signature and every file's SHA-256 before it replaces its copy, and store apps check the same signature and hashes, so a mirror can't change what gets installed.
