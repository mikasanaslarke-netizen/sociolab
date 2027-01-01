# Deploying the SocioLab demo

The repository is structured for deployment on [Streamlit Community Cloud](https://share.streamlit.io/). The app entrypoint is `app.py` in the repository root and its Python dependency is declared in `requirements.txt`.

## Current public demo

The deployed SocioLab prototype is available at [https://sociolab-social.streamlit.app/](https://sociolab-social.streamlit.app/). The app is currently a public, unauthenticated demo; use fictional or anonymized lesson notes only.

## Deployment steps

1. Sign in to Streamlit Community Cloud using GitHub.
2. Connect the GitHub account and authorize access to public repositories.
3. Select **Create app**.
4. Set:
   - Repository: `mikasanaslarke-netizen/sociolab`
   - Branch: `main`
   - Main file path: `app.py`
5. Keep a supported Python version in Advanced settings. The application is compatible with Python 3.10 and newer.
6. Deploy the app and copy its public `streamlit.app` URL.

The person deploying the app needs administrative access to the GitHub repository. Updates pushed to the selected branch are reflected in the deployed app.

## Privacy and public access

The demo is public and does not have user authentication. Text entered into a hosted app is processed by the hosting infrastructure. The application does not implement a report database, but that does not make the hosting environment exempt from logs or platform-level processing.

**Do not enter real student names, contact details, grades linked to identifiable students, health information or other confidential school records.** Use fictional or anonymized examples for testing.

Before sharing the link widely, verify the deployed app, its output, and the hosting provider's current privacy terms.

## Troubleshooting

- If deployment fails because a package is missing, verify that the package is listed in the root `requirements.txt`.
- If the wrong file is launched, confirm that the main file path is exactly `app.py`.
- If the app shows an outdated version, check that Community Cloud is connected to branch `main` and that the latest commit has finished deploying.

Official documentation:
- [Deploy an app](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy)
- [Connect GitHub](https://docs.streamlit.io/deploy/streamlit-community-cloud/get-started/connect-your-github-account)
- [App dependencies](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/app-dependencies)
