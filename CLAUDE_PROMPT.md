# Claude prompt — reproduce the current Richard Zeinoun website exactly

I own the Richard Zeinoun restaurant website. I am providing its actual source and published website files in `richard-zeinoun-exact-copy.zip`. Extract the archive and use these files directly to run an identical copy.

Live reference: https://richard-zeinoun.mario-koubayati.chatgpt.site/

## Goal

Preserve the website EXACTLY as supplied: word for word, design for design, image for image, color for color. This is a migration of an existing finished website. Reuse the provided HTML, CSS, JavaScript, images and videos. Do not recreate the design from a written description or screenshots.

## Authoritative files

- `website/dist/` is the complete, ready-to-serve public website. It is the authority for current appearance, content and behavior.
- `website/dist/styles.css`, `website/dist/theme.css` and `website/dist/app.js` must retain their original contents and loading order.
- `website/dist/assets/` contains all 36 current media files, including the logo, food photographs, founder photographs, video posters, kitchen videos, menu images and social sharing logo.
- `website/build.py`, `homepage.py`, `aboutpage.py` and `media_sections.py` are the original Python generators. Preserve them. You do not need to run them to serve the existing site. Historical notes do not override the supplied public HTML.
- `SHA256SUMS.txt` lists every original website file. Run `python3 verify_export.py` from the extracted bundle to verify them.

This snapshot is published version 9, source commit `390b77995a14fa6f588d4acc1dcb34eb476eb762`. Preserve the exact supplied snapshot even if the live reference changes later.

## Required pages and routes

| English | Arabic |
| --- | --- |
| `/` | `/ar/` |
| `/menu/` | `/ar/menu/` |
| `/about/` | `/ar/about/` |
| `/contact/` | `/ar/contact/` |

Serve each route's existing `index.html`. Serve `/assets/`, `/styles.css`, `/theme.css`, `/app.js`, `/robots.txt` and `/sitemap.xml` from `website/dist/` at the web root. Keep directory routes and language switching working, including direct page loads and refreshes.

## Preserve all details

1. Preserve every English and Arabic sentence, heading, menu item, price, caption, label, founder story, date, phone number, opening hour and address exactly. Do not proofread, rewrite, expand, translate again or add content.
2. Preserve both language versions, Arabic right-to-left layout, punctuation, numerals, text alignment and language links.
3. Preserve every color, gradient, typeface, weight, font size, line height, letter spacing, breakpoint, margin, padding, image crop, aspect ratio, border and hover/focus state. Retain the existing CSS cascade.
4. Use the supplied assets without generation, retouching, recompression, renaming or substitutions. Keep the current hero photographs, exploded burger image and ingredient callouts, About background blending, portrait, history sections and food cards exactly.
5. Preserve the existing mobile navigation, menu search and category filtering, query-string behavior, menu-image dialog, kitchen-video controls and offscreen pause behavior, floating WhatsApp button, phone links, Maps links, FAQ interactions and all other supplied behavior.
6. Keep video sizing, cropping, posters and playback behavior unchanged. Keep all existing accessibility attributes and reduced-motion behavior.
7. Preserve the page metadata, canonical URLs, alternate-language URLs, structured data, sitemap and social previews. The sharing image is the existing logo file `zeinoun-share-logo.jpg`. The source currently contains absolute URLs to the original site; retain them for this exact-copy task.
8. Fonts load from the original Google Fonts imports: DM Sans, Playfair Display, Noto Sans Arabic and Barlow Condensed, with the original weights. Allow these requests so typography matches. Do not substitute fonts or change the font imports. Google Fonts requires network access; these external font files are not bundled.

## Implementation

Extract the files and serve `website/dist/` directly as a static multipage website. There are no npm packages to install and no frontend compilation step is required. From the bundle root, run:

```bash
python3 verify_export.py
python3 serve.py
```

Then open `http://localhost:8000/`. On Windows, use `py` instead of `python3` if needed. Alternatively, `python3 -m http.server 8000 --directory website/dist` serves the same files.

If your environment requires a package script or hosting configuration, add only the minimum wrapper needed to serve these existing files. Keep wrappers outside the original website files. Do not convert the site to React, Tailwind or another framework. Do not merge it into one HTML file, embed media as base64, replace real pages with a screenshot, or simplify it into an artifact that drops routes or assets.

The original `.openai/hosting.json` is retained for provenance. Use the destination environment's own static hosting configuration for the copy. Do not publish changes to the original Site or use its project ID as a new deployment target.

If you cannot extract the ZIP or access the complete filesystem, say exactly what access is missing and ask me to provide the extracted folder. Do not approximate the site or silently omit media or pages.

## Acceptance checks

- Verify all original files against `SHA256SUMS.txt` before and after setup. The originals must remain byte-for-byte identical.
- Open all eight routes, including direct loads and English/Arabic switches.
- Compare desktop and mobile rendering at the same viewport sizes as the original, after fonts finish loading. Check spacing, wrapping, media crops and RTL layout.
- Check menu search and filters, menu-image dialog, navigation, FAQ, WhatsApp/phone/Maps links, video controls and social logo metadata.
- Confirm there are no missing images, styles, scripts or videos, and report any environment-specific limitation honestly.

Deliver the working copy and its run command. Do not propose redesigns, improvements or new features. The only desired result is the supplied site reproduced exactly.
