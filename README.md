# nih.ar

Personal website of Nihar Samantaray: notes, projects and pages, built from Markdown.

## Tech

- Built with [rynz](https://pypi.org/project/rynz/) 2.x: `rynz build --check`, preview with `rynz serve`
- Hand-written classless stylesheet in `resource/nss.css` (no classes, no inline styles)
- No JavaScript, no tracking, no cookies
- Hosted on GitLab Pages behind Cloudflare; CI minifies the CSS and pings IndexNow

## Layout

- `content/` — home, header and footer partials, and every page in `content/note/*.md`
- `template/` — `head.html` (shared head), home, note, list (`/notes`, `/tags`) and feed templates, `robots.txt`
- `resource/` — copied to the site as-is (CSS, images, icons, `.well-known/`, `humans.txt`, IndexNow key)
- `plugins/llms.py` — writes `/llms.txt` and `/llms-full.txt` at build time
- `ci/indexnow.py` — tells search engines about new URLs after each deploy
- `gem.py` — builds the Gemini capsule

## Frontmatter

```yaml
title: "A descriptive title, 40-60 characters"
subtitle: "The meta description, 120-160 characters"
tags: [home, linux]   # "home" = a post (home page, /notes, feed); others become /tags pages
date: 2026-12-19      # shown as "Last updated"
toc: true             # optional "On this page" box for long posts
```

## Links

- [nih.ar](https://nih.ar)
- [nihars.com](https://nihars.com) → nih.ar
- [nihars.in](https://nihars.in) → nih.ar
