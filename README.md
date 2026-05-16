# SmartDailyVibe Hugo Site

This repository contains a Hugo implementation of the SmartDailyVibe homepage, matching the provided warm editorial reference style.

## Run locally

Install Hugo Extended, then run:

```bash
hugo server
```

Open the local URL printed by Hugo.

## Deploy on GitHub Pages

1. Push this repository to GitHub.
2. In the repository settings, go to **Pages**.
3. Set **Source** to **GitHub Actions**.
4. Push to the `main` branch.

The included workflow builds Hugo and deploys the generated `public` site automatically.

## Customize

- Edit homepage markup in `layouts/index.html`.
- Edit all visual styling in `static/css/main.css`.
- Update site title, language, and description in `hugo.toml`.
