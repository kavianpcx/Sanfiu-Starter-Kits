# Responsive design review

The eight original kits retain distinct palettes and layouts. This pass improves how their real pages read, reflow, and respond; it does not add payment providers or turn sample forecasts into live data. The previews were captured from clean, seeded sites, not from HTML mockups.

| Kit | Focus of the design pass |
| --- | --- |
| Market | Clear hierarchy on filtered results, a visible active department, larger catalog controls, and a single column on narrow phones. |
| Marketplace | More legible product details and seller/catalog actions; responsive cards and clearer category selection. |
| Live | Readable event dates, booking controls and search results; the event grid adapts to narrow phones. |
| Academy | Course search feedback, labeled image links, and more readable lesson controls. |
| Tickets | Larger show filters, a visible current filter that preserves the search, and a more readable show list. |
| Devices | Search that preserves the selected category, a clear empty state, labeled image links, and no catalog-admin CTA for visitors. |
| Weather | Forecast cards wrap rather than hiding days, with readable readings and no duplicate hero description. |
| World Clock | Clearer converter and result, tabular clock numerals, a usable city search and empty state, and reflow at 320px. |

All eight add a keyboard skip link, visible focus, and reduced-motion behavior. Their Latin font subsets are bundled with open licenses inside each kit, with system fallback for unsupported characters. The three new kits have distinct layouts and save real form submissions in their own Django databases.

## Repeat the checks

From the repository root, in a Python environment:

```bash
python -m pip install -r templates/ecommerce/sanfiu-market/requirements.txt playwright
python -m playwright install chromium
python scripts/smoke_downloads.py
python scripts/browser_audit.py market marketplace live tickets academy devices weather world-clock studio relay fieldnotes --require-skip
```

The ZIP smoke test verifies the archive CRC and exact source parity, then migrates a fresh database and exercises the primary app flow. The browser audit checks public home, detail, sign-in and selected secondary pages at 320px, 390px, 768px and 1440px. It checks overflow, headings, broken images, page errors and skip-link focus, and exercises search and the time-zone converter. Use `--captures source` to replace the home previews; regenerate downloads with `python scripts/package_templates.py` afterward. Browser widths simulate mobile and tablet viewports; they do not represent hardware or screen-reader certification.
