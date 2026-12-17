# Deploy ADRSYA OS

## 1. Push the profile README

The repository must be public and named exactly **R7X-adrsya** to appear on the GitHub profile. The name ADRSYA OS is the design identity, not the repository name.

1. Extract the ZIP. Open the extracted `R7X-adrsya` folder.
2. At https://github.com/new create a public repository named `R7X-adrsya` under your account. If creating it empty for the CLI method below, do not initialize it with a README.
3. Run the following commands inside the extracted folder (Git must be installed):

```bash
git init -b main
git add .
git commit -m "Launch ADRSYA OS profile"
git remote add origin https://github.com/R7X-adrsya/R7X-adrsya.git
git push -u origin main
```

Alternatively, copy these files into an existing clone of your profile repository, including the hidden `.github` directory, review the changes with `git diff`, then commit and push. Do not force-push or overwrite existing work without a backup. GitHub web upload can also be used, but make sure the workflows are present in `.github/workflows/`.

Open https://github.com/R7X-adrsya after pushing.

## 2. Activate the contribution city

The included empty city is explicitly labelled “awaiting sync”; it does not display invented contributions.

1. In the profile repository, open **Actions → Refresh contribution city → Run workflow** on your default branch.
2. The workflow first tries its built-in repository token. It uses GitHub's GraphQL API to retrieve calendar counts and writes the generated SVG back to the default branch using Actions' write permission.
3. If the GraphQL request fails because the built-in token cannot access the user calendar, create a personal access token with the minimum permissions that permit the calendar query. A classic token with optional `read:user` scope can include private/internal contributions available to the token; consider whether you want those counts public. No repo scope is needed for this read-only query. In **Settings → Secrets and variables → Actions → New repository secret**, name it `CONTRIBUTIONS_TOKEN`. Never put your token in README or commit it. Re-run the workflow.
4. If the push fails, check **Settings → Actions → General → Workflow permissions**, organization restrictions, and branch protection. The workflow needs permission to write repository contents. Do not disable required protection; adjust the generated-asset publishing process if necessary.

The schedule runs daily at 04:23 UTC (09:53 IST), subject to GitHub scheduler delays. The workflow fetches the calendar of the repository owner. Failed API requests preserve the previous image; no fabricated activity is used. The bot commits only when the SVG changes. Scheduled workflows can be disabled by GitHub after inactivity.

## 3. Customize and test

- Edit `README.md` for bio, project descriptions and achievements.
- Edit `scripts/build_assets.py` for artwork, then run `python scripts/build_assets.py`.
- Run `python -m unittest discover -s tests -v` to validate the assets and test the city with a synthetic fixture.
- To run the real generator locally, set `GH_TOKEN` securely in the environment and run `python scripts/contribution_city.py --login R7X-adrsya`. To generate only the labelled placeholder, use `--placeholder`.
- Replace the broad repository navigation link with exact project URLs only after checking them.

## Compatibility and privacy

All artwork is local SVG, with native SVG animation (no scripts, tracking pixels, remotely hosted widgets or custom README CSS). The image itself has static content if animation is disabled. Rendering can vary by GitHub's image proxy, browser, accessibility settings and caching. SVG motion is decorative; no radar is really scanning anything. The workstation is an illustration, not your actual desk. The profile README cannot replace GitHub's sidebar, navigation or native contributions panel.

The included achievement and project text is based on your supplied background; check details before public publishing. Only totals and daily calendar counts are used by the city, not commit messages or private repository names. Review whether you want any private activity counts included before running with a personal token.

References:
- https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme
- https://docs.github.com/en/graphql/reference/users
- https://docs.github.com/en/actions/security-for-github-actions/security-guides/automatic-token-authentication
