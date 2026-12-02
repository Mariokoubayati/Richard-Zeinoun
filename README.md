# Richard Zeinoun — website

## Changes since the original snapshot

The first commit in this repository is the untouched export of published version 9. Since then:

- **Menu** synced to the owner's corrected menu PDF (December 2026): every price, plus added and removed items (87 items per language). Data lives in `categories` in `website/build.py`.
- **Opening hours**: Tuesday–Sunday, 10 am–10 pm; closed Monday (footer, contact page, FAQ, homepage).
- **Menu images** (`assets/menu-1.png`, `menu-2.png`) are now the two full pages of the corrected menu PDF, including its footer (Tue–Sun 10 AM–10 PM · Monday closed).
- `SHA256SUMS.txt` now records the current files, so `verify_export.py` checks this version.

To change the menu or text: edit `website/build.py` / `homepage.py`, then run `python3 build.py` inside `website/` (delete the `__pycache__` folder afterwards) and refresh the checksums.

## Free hosting (Cloudflare)

Cloudflare's free plan allows commercial sites and has no bandwidth cap. `wrangler.jsonc` tells Cloudflare to serve `website/dist` as-is.

In the Cloudflare dashboard: **Workers & Pages → Create → Import a repository**, pick this repository, then set:

| Setting | Value |
| --- | --- |
| Build command | *(leave empty)* |
| Deploy command | `npx wrangler deploy` (the default) |

Each push to `main` redeploys. The site goes live at `richard-zeinoun.<your-subdomain>.workers.dev`. You can buy the domain in Cloudflare (Domain Registration) and attach it under the Worker's **Settings → Domains & Routes**.

**Once the domain is live:** canonical links, language alternates, the sitemap and social preview images still point to `richard-zeinoun.mario-koubayati.chatgpt.site`. Change `BASE` at the top of `website/build.py` (it also regenerates `robots.txt` and `sitemap.xml`) and rebuild, or search engines will keep sending people to the old address.

---

# Original export notes

This folder contains all 56 tracked files from the source commit used for published version 9. The original files in `website/` are unchanged. `website/dist/` contains all eight English and Arabic pages, styles, scripts and 36 media assets. The ready-to-serve public folder has 49 files.

## Use with Claude

Provide the ZIP and paste the full text of `CLAUDE_PROMPT.md`. If the Claude environment cannot inspect ZIP attachments, extract this folder into its working project. An environment with filesystem and server access is needed to run the complete multipage site.

## Run locally

From this folder:

```bash
python3 verify_export.py
python3 serve.py
```

Open http://localhost:8000/. Use `py` on Windows if `python3` is unavailable. An optional port may be supplied as `python3 serve.py 8080`. Stop the server with Ctrl+C.

## What is preserved

The source, generated HTML, CSS, JavaScript, logo, food images, About media, video clips, posters, menu scans, social logo, metadata and route structure are retained exactly. No rebuilding is needed. The Python generators are included for completeness; rebuilding is unnecessary for the exact-copy setup.

The original Google Fonts imports remain external and require internet access. Maps, WhatsApp and telephone links retain their original targets. Absolute canonical, language-alternate and social-image URLs still point to the original domain, matching the source. Any future domain migration is a separate change.

`.openai/hosting.json` records the original Sites project; do not use it to deploy over the original. Configure the new host to serve `website/dist/` at `/`, without replacing directory routes with a single-page fallback.

`SHA256SUMS.txt` and `verify_export.py` allow repeatable checks that none of the original files changed. `export-info.json` records the source version and included files. This export excludes Git history, credentials and temporary workspace files.

The source commit matches the successful published version reported by Sites. All local HTML and CSS file references were checked and resolved. Direct HTTP comparison with the live pages was blocked by HTTP 403 in the export environment; no screenshot comparison was performed.
