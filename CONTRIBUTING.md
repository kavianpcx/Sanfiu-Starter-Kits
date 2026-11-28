# Adding a starter kit

Keep each project independent under `templates/<category>/<kit-name>/`. Include its own dependency list, environment example, migrations, sample-data command, admin workflow, English UI copy, and setup guide.

## Before opening a pull request

- Capture the running site in desktop and mobile widths. Add `preview.webp` and `preview-mobile.webp` to the kit and link them in both READMEs.
- Give the kit a separate ZIP link in the root gallery.
- Make common settings and account changes in `shared/sitekit/`. Run `python scripts/sync_sitekit.py` to copy them to the independent source folders.
- Explain features, setup, sample credentials if any, and missing integrations.
- Keep secrets, customer data, local databases, and generated credentials out of Git.
- Use original names, copy, layouts, and assets. Do not reuse another site's logo, source code, or proprietary imagery.
- Document production changes, including storage, payments, email, security, and deployment.
- Bundle original or redistributable sample media. Document terms for third-party assets and services.
- Regenerate ZIP archives with `python scripts/package_templates.py`. From an environment with the kit dependencies installed, run `python scripts/smoke_downloads.py`.
