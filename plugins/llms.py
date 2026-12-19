"""llms.txt for nih.ar: a plain-Markdown map of the site for AI tools (https://llmstxt.org).

Writes two files at build time:
  /llms.txt       - who I am, key pages, every note with a one-line summary
  /llms-full.txt  - the full Markdown of every note, newest first
"""

# Pages listed under "About" in llms.txt, in this order (slug -> label)
ABOUT = ["nihar", "now", "uses", "projects", "link", "colophon", "resume", "privacy"]


def register(rynz):
    @rynz.generator
    def llms(site, render):
        cfg = site.config
        out = [f"# {cfg['title']}", "", f"> {cfg['description']}", ""]
        # short context line so a model knows the site's rules and licence
        out += ["Personal site of Nihar Samantaray. Plain HTML, no JavaScript, no tracking. "
                "Content is CC BY 4.0. Feed: " + cfg["url"] + "/rss.xml", ""]

        # key pages
        out += ["## About", ""]
        for slug in ABOUT:
            page = site.page(slug)
            if page and not page.noindex:
                out.append(f"- [{page.title}]({page.permalink}): {page.description}")
        out.append("")

        # every post, newest first
        out += ["## Notes", ""]
        for post in site.posts:
            out.append(f"- [{post.title}]({post.permalink}): {post.description}")
        out += ["", "## Optional", "", f"- [All notes in full]({cfg['url']}/llms-full.txt)", ""]
        yield "llms.txt", "\n".join(out)

        # full text of every post
        full = [f"# {cfg['title']} - all notes", ""]
        for post in site.posts:
            date = post.last_updated.isoformat() if post.last_updated else ""
            full += ["---", "", f"# {post.title}", "", f"URL: {post.permalink}", f"Updated: {date}", "",
                     f"> {post.description}", "", post.body.strip(), ""]
        yield "llms-full.txt", "\n".join(full)
