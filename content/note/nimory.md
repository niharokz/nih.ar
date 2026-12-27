---
title: "How My Homelab Works, Explained as a House"
description: "A tour of nimory, my home server, in plain words: every app, how they share data, what the local AI does and how new versions go live. With a film."
tags: []
toc: true
---

nimory is one small computer that is always on. It keeps my photos, notes and lists, and it runs apps that I wrote myself. This page explains all of it without assuming that you know what a server is. For the technical side, read [the homelab post](/homelab_nimory).

<figure>
<a href="https://youtu.be/Z5YypG2LY6s"><img src="/assets/nimory/poster.webp" alt="Watch the film on YouTube: the house at night with a play sign on it" width="1920" height="1080"></a>
<figcaption><a href="https://youtu.be/Z5YypG2LY6s">Watch the film on YouTube</a>, 4 minutes 25 seconds, with a voice and captions. This page loads nothing from YouTube until you click. The voice is made by a computer, and the names and dates are made up.</figcaption>
</figure>

## The whole house

Think of nimory as a house. Every app has a room, a job and a neighbour it works with. Open the picture to see it in full size.

<a href="/assets/nimory/nimory-house.png"><picture>
  <source srcset="/assets/nimory/house-dark.webp" media="(prefers-color-scheme: dark)">
  <img src="/assets/nimory/house-light.webp" alt="A house cut open. In the attic Kronos, the night watchman. Below it Nimo, the local AI Ollama and the photo room. Then the kitchen with the notes folder on the table. Then Caddy at the door, Bezel and the storeroom Trove. In the basement the AI workshop, the inspector Relay and my tools. A tunnel leads to the internet, a private path to my phone." width="1920" height="1080">
</picture></a>

Full size: [at night](/assets/nimory/nimory-house.png), [by day](/assets/nimory/nimory-house-day.png).

## The ground and the walls

* **The computer** — A Dell OptiPlex Micro, about the size of a thick book: 6 processor cores, 16 GB of memory, a 1.8 TB disk. It is quiet and uses little power.
* **Debian** — The operating system, so the ground everything stands on. I chose it because it hardly ever changes.
* **Docker** — Builds the walls. Every app lives in a *container*, a closed room with only the things it needs. If one app breaks, the others carry on. If I want to replace one, I replace one room and not the house.

Each room also has limits. An app gets so much memory and no more, and most of my own apps cannot change their own program files.

## The ways in

There are three ways into the house, and none of them is an open door to the street.

| Way in | For whom | How it works |
|---|---|---|
| **Cloudflare Tunnel** | visitors from the internet | nimory itself builds a connection out to Cloudflare. Visitors come back through it. The router has no open door |
| **AdGuard** | devices at home | the signpost: it knows the name of every room, and it stops most ads and trackers |
| **Tailscale** | only me | a private, encrypted path between my own devices. I use it to look after the server |

Whoever comes in to see a page meets **Caddy**, the doorman. Caddy reads which address you asked for, makes sure that the connection is encrypted, and shows you to the right room.

## The kitchen table

This is the idea that holds everything together. In the middle of the house is one folder with my notes and lists, all of them **plain text files**. There is no big database between my own apps. An appointment looks like this:

```yaml
- title: Dentist
  date: 2027-01-15
  time: "17:00"
  status: open
```

I can read that, change it by hand, and still open it in twenty years. The apps hardly ever talk to each other. They read and write the same sheets of paper:

| On the table | Who writes it | Who reads it |
|---|---|---|
| Events | Natlas, Nimo, Kronos, my phone | all of them, and the widgets on my phone |
| Notes | MnemoTXT, Nimo, my phone | Nimo, when I ask something |
| Runs and health | Kinetiq, Natlas | Kinetiq, Natlas |
| Subscriptions | Natlas, Kronos | Kronos, which moves the due dates |
| Messages to me | Kronos, Trove | Nimo, which sends them |

Two house rules keep that peaceful. An app changes only its own line and leaves everything else as it is. And it writes the new sheet beside the old one and then swaps them, so nobody ever reads half a page.

**Syncthing** is the courier. When a sheet changes, it brings a copy to my laptop and my phone. That is why my notes also work on a train without internet.

## Who lives here

### Apps I wrote

| App | Its job in the house | Public? |
|---|---|---|
| **[Bezel](/bezel)** | the dial in the hall: one look and I know how the server is | [open source](https://gitlab.com/niharokz/bezel) |
| **Kronos** | the night watchman: does jobs at fixed times | [open source](https://gitlab.com/niharokz/kronos) |
| **Omnimo**, called Nimo | my assistant in Telegram, and the only one that sends me messages | [open source](https://gitlab.com/niharokz/omnimo) |
| **Natlas** | keeps my lists: events, subscriptions, belongings, health | [open source](https://gitlab.com/niharokz/natlas) |
| **MnemoTXT** | the notepad, on the web, the laptop and the phone | [open source](https://gitlab.com/niharokz/mnemostxt) |
| **Arthik** | double-entry money tracking. It runs here as a public demo, I don't use it myself | [open source](https://gitlab.com/niharokz/arthik) |
| **Kinetiq** | my runs from Strava, and health data from watch and phone | not public |
| **Trove** | the storeroom: it gets a link and brings the video or the file | not public |
| **Relay** | the inspector: tests and installs every new version | not public |

The ones for the server are written in Go. Each is one small program that starts in a moment. Most of them need less space than a handful of phone photos.

### Apps on my phone

* **Kshan** — widgets for the home screen: events, weather, health, lights. It reads the same sheets as the server. Not public.
* **Median** — plays my music and films and shows my photos. Not public.
* **Rahi** — the home screen I built before Kshan. Kshan has replaced it.

Natlas, MnemoTXT, Kinetiq, Trove and Arthik also have a phone app.

### Apps that others made

| App | What I use it for |
|---|---|
| **Immich** | my photos. It recognises faces, and finds pictures by what is in them |
| **PostgreSQL** | the database behind Immich, like a card index for the photos. Nothing else uses it |
| **Syncthing** | the same files on server, laptop and phone |
| **Ollama** | runs AI models on my own computer |
| **Caddy, cloudflared, AdGuard Home, Tailscale** | the doorman and the ways in, see above |

Good software already exists for these jobs, so I did not write my own.

## A day in the house

1. **At night**, while I sleep, Kronos makes its rounds. It tidies the inbox, moves due dates forward, fetches my calendar and writes the agenda for the day. Then it makes an encrypted backup, and opens it once to be sure that it works.
2. **Later in the night**, Debian and the apps made by others get their updates.
3. **In the morning**, Kronos leaves the briefing in a tray. Nimo picks it up and sends it to my phone.
4. **During the day** I write notes, tick things off and go running. Everything lands on the same table.

The tray is my favourite detail. Kronos cannot send a message, because it doesn't have the key to Telegram. It only puts a note into a folder, and Nimo looks there every few seconds. If Nimo is off for a while, the note waits.

## What the AI does

Two different kinds of AI have a job here. It is worth keeping them apart.

### Nimo, the one I talk to

I can write to Nimo in plain words, for example "What is due this week?" or "Dentist Friday 5pm". This happens with a question:

<img src="/assets/nimory/ai.webp" alt="Nimo at a desk with the question: private, yes or no? In the next room sits Ollama, the local AI, in front of a bookshelf." width="1600" height="720" loading="lazy">

1. **Simple code looks first.** It searches my events and notes and works out the dates. That is quick, and it does not guess.
2. **Is it private?** My notes, what Nimo remembers about me, and anything about money, passwords or my address count as private. Fixed rules decide that, not an AI.
3. **Private questions stay at home.** Ollama answers them with a model that runs on nimory itself.
4. **Other questions go to DeepSeek**, a big AI on the internet, because it is faster and knows more. It gets the question, the recent public part of our chat, and the titles and dates of events that match.
5. **If DeepSeek doesn't answer**, or if the small monthly budget is used up, the model at home takes over.

### The local model

A *model* is one big file, here just under 5 GB, that has learned from a lot of text which word is likely to come next. Mine are open models from the Qwen and Gemma families. It works without internet, and nothing you ask it leaves the computer. The price is patience: without a big graphics card, an answer takes a minute or more.

* **It does** — answer private questions, put the morning briefing into words, and pick out facts that Nimo should remember.
* **It may use** — at most half of the processor, one question at a time, and only while enough memory is free. Two minutes after an answer it leaves the memory again.
* **It never decides** — to delete, restart or install something. It writes text, and that is all.

### The AI that helps me build

I decide what I want, look at the result, and say yes or no. An AI writes much of the code with me. It works in a locked workshop: a container that holds only the source code. It does not see my photos, my notes folder, my passwords or my keys, and it cannot put anything live.

## How a new version moves in

<img src="/assets/nimory/release.webp" alt="The AI in its locked workshop on the left. Next door Relay, the inspector with a hard hat, and three signs crossed out: photos, keys, live." width="1600" height="720" loading="lazy">

1. The AI and I change the code and save it as a new version.
2. **Relay** builds it in a closed container and runs its tests.
3. Only if they pass does Nimo ask me in Telegram, in one sentence: this is new, shall I put it live?
4. **I tap.** Nothing goes live without that.
5. Relay makes a copy of the data, starts the new version and checks that it is well.
6. If it is not, the old version comes back by itself.

The phone apps go the same way. At the end I get a link and install the new version.

## The tool shelf

Some things are too small to be an app, but I use them every day.

**[narch](https://gitlab.com/niharokz/narch)** is my box of small command line tools:

* `server_setup` — makes a fresh Debian server ready: my user, my shell, Docker, and login only with a key. It can first show what it would do.
* `niharfetch` — says hello when I log in: load, memory, disk, containers and updates.
* `headerize` — puts my name and the date at the top of a script, and keeps the date up to date.
* `downloader` — fetches files and torrents, and stops when they are complete.
* `shellfunctions` — unpacks any kind of archive with one command, and packs folders, with a password if I want.

They got a big clean-up in December 2026. Some old tools went, because Kronos does their job now. The rest are safer with files, and tests run at every change.

**[dotfiles](https://gitlab.com/niharokz/dotfile)** are my settings: the shell (zsh), the editor (Neovim) and my shortcuts. The prompt shows where I am and whether something is not saved in Git yet. And `rm`, the command that deletes files, does not delete here. It moves them to a folder from which I can bring them back.

Besides Docker, little is installed on Debian itself: zsh, Neovim, Git, tmux and a few helpers such as fzf, bat and jq.

## Small dictionary

* **Homelab** — servers at home, for use and for fun.
* **Server** — a computer that does jobs for other devices.
* **Container** — a closed room for one app.
* **Reverse proxy** — the doorman who sends each visitor to the right app.
* **DNS** — the phone book that turns a name into an address.
* **Tunnel** — a connection from inside to outside, so that no door has to stay open.
* **Model** — the big file that an AI thinks with.
* **Deploy** — to put a new version live.
* **Open source** — everybody may read, use and change the code.

## Why all this

I could rent most of it. But this way my notes are files that I can read, my photos hang in my own house, and when something bothers me I can change it. It is also the best hobby I know.
