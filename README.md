# nih.ar

Personal website of Nihar Samantaray: notes, projects and pages, built from Markdown with [rynz](https://pypi.org/project/rynz/) 2.1.

## Build and preview

```bash
pip install -U "rynz[images]>=2.1.1,<2.2"
rynz build --check --strict
rynz serve
```

`rynz serve` listens on 127.0.0.1 only.

## Rules

- No `class` attributes, no inline `style=`, no JavaScript (JSON-LD is the only `<script>`)
- No tracking, no cookies, no third-party requests, no web fonts
- Every URL is `https://nih.ar/<slug>`

## Layout

- `rynz.yml`: site settings (SEO, feeds, llms.txt, Gemini, IndexNow, robots, humans/security.txt)
- `content/_index.md`: home page text
- `content/note/*.md`: every page; `type: post` makes a dated post (home list, /notes, feed, Gemini)
- `content/_partials/`: header nav, footer nav, home footer, Gemini header
- `templates/`: nih.ar's own templates; their markup is what `resource/nss.css` styles
- `resource/`: copied as-is; `nss.css` is the hand-written classless stylesheet, also used by other nihars.com sites

## Frontmatter

```yaml
title: "A descriptive title, 30-60 characters"
description: "The meta description, 120-160 characters"
type: post            # posts only; leave it out for pages
tags: [linux, shell]
created: 2024-04-15   # posts keep their own dates
updated: 2024-04-15   # pages take created/updated from git
toc: true             # "On this page" box (off unless set)
```

## Resume

`/resume` is `content/note/resume.md`. `/resume/enbd` is `content/note/resume_enbd.md`, a version for one kind of job: `noindex`, linked nowhere.
The downloads are made from these two pages. After a change of the text:

```bash
node tools/resume.mjs            # writes resource/resume.pdf, resource/resume.md and resource/resume/
python tools/resume_check.py     # reads them back, for lost or stuck words
```

`.gitlab-ci.yml` copies `resume.html` to `resume/index.html`, because the folder `resume/` has the same name as the page.

## Deploy

GitLab CI builds `main` with full git history and publishes to GitLab Pages, served on nih.ar through Cloudflare, then pings IndexNow.
