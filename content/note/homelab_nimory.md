---
title: "nimory: How I Run My Own Internet at Home"
description: "How I run files, photos, notes, health data and a self-hosted AI on one home server with Go apps, Docker, Caddy and a Cloudflare Tunnel."
type: post
tags: [homelab, self-hosting]
created: 2026-06-06
updated: 2026-12-27
toc: true
---

[nimory](https://home.nihars.com) is a single machine running everything I need — files, photos, notes, scheduling, health data, and a self-hosted AI persona.
No subscriptions. No third-party dependency for the things that matter.

This is the technical write-up of how it's built. If you'd rather have it without jargon, there is [a tour of nimory as a house](/nimory), with a four-minute film and a big picture.

<picture>
  <source srcset="/assets/nimory_arch_dark.webp" media="(prefers-color-scheme: dark)">
  <img src="/assets/nimory_arch_light.webp" alt="Three ways in: a Cloudflare tunnel, AdGuard at home and Tailscale for SSH. Caddy is the one front door to the apps, and the apps share a vault of plain files.">
</picture>

---

## Hardware 🖥️

A Dell OptiPlex 7060 Micro. Small form factor, low power, silent enough to ignore.

* Hostname : nimory
* OS       : Debian 12 (Bookworm)
* CPU      : Intel i5-8400T — 6 cores, up to 3.3 GHz
* GPU      : Intel UHD 630 (integrated) — now doing real work, see Photos below
* RAM      : 16 GB
* Storage  : 1.8 TB NVMe SSD

Storage is one LVM volume. It runs continuously with minimal intervention and low power usage.

---

## Access Model 🌐

### Internet (Cloudflare Tunnel)

No ports are exposed on the router. nimory establishes an outbound encrypted tunnel.

    Browser → Cloudflare DNS → Cloudflare Tunnel → cloudflared → Caddy → App

* Public apps served via `*.nihars.com`
* TLS + routing handled by Caddy
* Home IP never exposed

### Admin (Tailscale)

I reach the server itself only over Tailscale, a private WireGuard mesh between my own devices.

* Works from anywhere
* No public SSH exposure

### Local LAN

AdGuard resolves local domains:

    Device → AdGuard DNS → Caddy → App

* `*.nimory` domains
* No external routing
* Ads/tracking blocked

### Access Summary

* Internet → apps via Cloudflare, SSH via Tailscale
* LAN → apps via AdGuard, SSH via Tailscale

---

## Reverse Proxy 🧭

All web traffic passes through a single entry point: **Caddy**. No app publishes a port of its own. The one other container that does is AdGuard, because it has to answer DNS at home.

* Handles TLS termination
* Routes based on domain
* Applies security headers

Security headers:

    Strict-Transport-Security: max-age=31536000; includeSubDomains; preload
    X-Content-Type-Options: nosniff
    X-Frame-Options: SAMEORIGIN
    X-XSS-Protection: 1; mode=block
    Referrer-Policy: strict-origin-when-cross-origin

Each app has a public name under `nihars.com`, which comes in through the tunnel, and a local one under `.nimory`, which only works at home. The ones meant for visitors are [Bezel](https://home.nihars.com), the start page, and the public demo of [Arthik](https://arthik.nihars.com). Most of the others ask for a login first.

Nextcloud is gone — I never used it day-to-day, so it wasn't replaced with anything. One less thing to maintain.

---

## Containers 📦

Each service runs in isolation and communicates over a shared internal network.

* Network: `homelab`
* Communication via container names
* No external exposure unless routed by Caddy
* Bezel has a network of its own that only Caddy shares, without a way out
* Every container has a memory limit, small rotating logs and, where it makes sense, a health check. All compose files have the same shape, so I find my way in each of them

### Edge + Networking

* caddy → reverse proxy
* cloudflared → tunnel client
* adguard → DNS + ad blocking

### Infrastructure

* postgres (pgvector) → database — now used only by Immich

### Files + Sync

* syncthing → folder sync (notes, documents, music)

### Photos (Immich)

* immich-server → API, web UI and background jobs — the old separate worker container is gone, merged into one process
* immich-machine-learning → face detection, smart search
* immich-redis → now Valkey, not Redis, and kept on its own isolated internal network so nothing else on the homelab network can reach it — disposable by design, no persistence
* immich-albums → a helper that turns folders into albums
* Photos get real hardware video transcoding now, via the box's integrated GPU (Intel QuickSync, `/dev/dri` passthrough)

### AI Runtime

* ollama → local model runtime: one model at a time, a small one for quick jobs and one of just under 5 GB for answers. At most half of the cores, a hard memory limit, and the model is unloaded after two minutes

### Custom apps (all Go, all single static binaries)

* bezel → the start page: server, links and what each app does
* natlas → personal data manager (events, subscriptions, inventory, health, birthdays)
* kronos → nightly automation and scheduling
* omnimo → the AI persona + the only thing that talks to Telegram
* mnemostxt → notes (file-based)
* kinetiq → runs from Strava, health data from the phone
* trove → share folder, downloads and my own phone apps
* arthik → personal finance, double-entry, here as a public demo
* relay → tests, builds and deploys all of the above; the only one that is not Go but a set of shell scripts

---

## The Custom Apps 🧩

All of them are Go: small images, fast rebuilds, no dependency trees to manage. Everything else on this machine — Caddy, Immich, Syncthing — is infrastructure in service of these:

**[Bezel](/bezel)** is the start page, and the newest one. It replaced the old dashboard: not a grid of tiles but a dial you turn, like the bezel of a watch. The server is one stop on it, every link is another, and on the back it shows which app reads and writes which data. It's open source.

**Natlas** is the web UI for the flat-file vault — events, subscriptions, inventory, health, birthdays. The thing I like most about the rewrite: plugins are now pure YAML files, not Python modules. A new kind of data is a config file, not code.

**Kronos** replaces the old Taskmaster — same nightly pipeline (archive rollover, inbox cleanup, subscriptions, event lifecycle, calendar sync, daily briefing, encrypted backups), same one-container-one-scheduler design, but it no longer talks to Telegram directly. More on that below.

**Omnimo** replaces the old Telegram bot and chat backend, combined into one binary. It's the AI persona — reachable as a Telegram bot I talk to directly — and it picked up a download manager (`/download` a link, video, or torrent straight into my share folder) along the way. Plain code first finds the matching events and notes. Then fixed rules decide: a question that touches notes, money, passwords or my address only goes to the local Ollama model. Everything else goes to DeepSeek first, with a small monthly budget, and falls back to Ollama.

**MnemoTXT** is the notes app, called samanote in the last version of this post — a markdown editor with live preview, directly over the same vault, no database or index underneath it. It also exists for the desktop and the phone.

**Kinetiq** replaced the static health site. It takes runs from Strava and sleep, steps and heart data from my phone, and keeps all of it in one Markdown file. It's the only app that reads Health Connect; Natlas shows the same file.

**Trove** is the share folder with a face: files, links that expire, downloads, and the place where my own Android apps come from.

**Arthik**, the double-entry finance app, runs as a public demo. I don't use it myself.

They read and write plain YAML and Markdown files in the same Obsidian vault — no database, no API layer between most of them. That part hasn't changed and isn't going to: I can open any of these files by hand and understand exactly what's in it.

### How three of them talk to each other without a database

This is the part I actually find interesting enough to write about. Natlas, Kronos, and Omnimo all touch the same vault, and two small conventions are what let them cooperate without stepping on each other:

* **The outbox.** Only Omnimo is allowed to send a Telegram message. Kronos doesn't have a bot token anymore — when it needs to notify me about something, it drops a small JSON file into a shared `outbox/` folder instead. Omnimo polls that folder every few seconds and delivers whatever it finds. If Omnimo's down, Kronos keeps running — the message just waits.
* **Write aside, then rename.** A file in the vault is never changed in place. The app writes a new file next to it and renames it over the old one, so nobody ever reads half a file. Two apps writing the same file in the same second could still cost one of the two changes — for one person's data that's an accepted trade-off, not an oversight.

---

## New Versions by a Tap 🚀

I got tired of deploying by hand, so there's a small tool for that, Relay. It isn't public, but the idea is simple. The code itself I write together with an AI, which works in a container that sees only the source code: no data, no secrets, no way to deploy.

    commit → tests in a closed container → message in Telegram → I tap Deploy
      → copy of the data → build → start → health check → live

* Nothing goes live that hasn't passed its tests, and nothing without my tap
* If the new version doesn't answer, the old one comes back by itself
* The bot can't deploy anything on its own. It can only pass on my answer to a question that Relay asked, with a code that works once
* If a version decides what runs on the server — a Dockerfile, a compose file — it asks a second time

---

## Storage 💾

All data lives on the host, outside the containers, in two places: one folder for the settings of each app, one for the data.

* **The vault** — events, notes, subscriptions, health, inventory and the outbox, all as text files
* **Documents, music, photos** — ordinary folders
* Containers mount only the folders they need, so a rebuild never touches data
* Syncthing keeps the vault, documents and music the same on laptop and phone
* The settings of the containers are in Git, too. Secrets are not

---

## Automation ⚙️

Kronos runs its own scheduler inside one container, against a job list, and works through the same nightly pipeline:

    archive rollover → inbox cleanup → subscriptions → event lifecycle
      → calendar sync → daily agenda → encrypted backup
      → morning briefing → hand it to Omnimo → Telegram

A backup only counts when Kronos could open it again. By day a few small monitors run, for example for the price of gold and of domains.

---

## Security Model 🔐

* No open router ports
* No public SSH, the server is managed over Tailscale
* Internal-only databases, and Postgres now has exactly one consumer (Immich) instead of several
* Immich's job queue is isolated on its own internal network, unreachable from anything else
* `no-new-privileges` enabled on hardened containers; most of my own apps also run with a read-only root filesystem
* All web access via Caddy
* Secrets never in Git, compose files or app config, and each app gets only the ones it needs

The old dashboard had one deliberate exception: read access to the host and to the Docker socket. Bezel doesn't need it. Relay writes a small file with what runs and in which version, and Bezel reads only that. It sits on a network of its own without a way out.

Immich's photo server gets the GPU device, for hardware video transcoding, and nothing else of the host's hardware.

---

## The Host Itself 🧰

Little is installed on Debian besides Docker and Tailscale: zsh, Neovim, Git, tmux and a few helpers. Two public repositories make it feel like home:

* [narch](https://gitlab.com/niharokz/narch) — my small command line tools. Its `server_setup` turns a fresh Debian into a server with my user, shell, Docker and login only by key, and has a dry run
* [dotfiles](https://gitlab.com/niharokz/dotfile) — zsh, Neovim, a prompt with Git details, and an `rm` that moves files away instead of deleting them

---

## Next 🚧

* Quiet night work for the local model, like tagging notes and a review on Sunday
* Search by meaning over the vault, not only by words

---

nimory runs quietly and stays out of the way.

It's not complex for the sake of it. Just controlled, predictable, and entirely mine.
