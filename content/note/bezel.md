---
title: "Bezel: A Homelab Dashboard You Turn, Not Scroll"
description: "Bezel shows a home server and its links on one rotary dial: vitals, live checks and a map of the data each app uses. One small Go binary, open source, MIT."
tags: []
toc: true
---

Bezel is the start page of [nimory](/homelab_nimory), my home server. It is not another grid of tiles but a dial, like the bezel of a watch: whatever sits under the needle shows in the middle.

<figure>
<a href="https://www.youtube.com/watch?v=gG2VS6DONjU"><img src="/assets/bezel/guide.webp" alt="Watch the guide on YouTube: a drawn watchmaker robot beside Bezel's dial in a gold ring, with a play sign" width="1280" height="720"></a>
<figcaption><a href="https://www.youtube.com/watch?v=gG2VS6DONjU">Watch the complete guide on YouTube</a>, 9 minutes, with a voice and captions. This page loads nothing from YouTube until you click. The voice is made by a computer, and the server in it is made up.</figcaption>
</figure>

The guide goes from nothing to a dial of your own. Straight to a part:

* [1:50 Install it with Docker](https://www.youtube.com/watch?v=gG2VS6DONjU&t=110s)
* [2:56 Install it without Docker](https://www.youtube.com/watch?v=gG2VS6DONjU&t=176s)
* [3:31 How to use it](https://www.youtube.com/watch?v=gG2VS6DONjU&t=211s)
* [4:35 Make it yours](https://www.youtube.com/watch?v=gG2VS6DONjU&t=275s)
* [6:40 Keep it safe](https://www.youtube.com/watch?v=gG2VS6DONjU&t=400s)
* [7:19 Make it do more](https://www.youtube.com/watch?v=gG2VS6DONjU&t=439s)

## Turn it

Turn the dial with a click, the scroll wheel, a drag, a swipe or the arrow keys. The server itself is one stop: memory, disk, load, uptime and temperature. Every link is another, with a live check of whether it is up and how fast it answers.

<figure>
<video controls preload="none" playsinline width="1920" height="1080" poster="/assets/bezel/poster.webp" src="/assets/bezel/bezel-demo.mp4"><a href="/assets/bezel/bezel-demo.mp4">Watch the film (1.3 MB)</a></video>
<figcaption>24 seconds, no sound, 1.3 MB. It loads only when you press play. Everything in it is made up.</figcaption>
</figure>

<img src="/assets/bezel/dial-link.webp" alt="Bezel's dial: links around the ring, the chosen one in the middle with its response time" width="1200" height="750" loading="lazy">

## Turn it over

A pocket watch has a back, and so has Bezel. It shows what each app does and, after a login, which data it reads and writes. So before I change something, I see what else touches the same data.

<img src="/assets/bezel/other-side.webp" alt="The second side: an app on the left, lines to the data it reads and writes on the right" width="960" height="486" loading="lazy">

## What is in it

* **Small** — One Go binary without dependencies, one YAML file, no database. It writes nothing to disk.
* **Locked down** — Runs in a read-only container without any privileges. A password for the whole page or only for the map.
* **Plugins** — Last night's job run, the age of a backup, or a reading from a JSON address, a file or a script.
* **On the phone** — It fits every screen and installs like an app.
* **Eight themes** — Five dark, three light, or whatever the device prefers.

<img src="/assets/bezel/dial-dark.webp" alt="The theme Nimory: dark with teal" width="1200" height="750" loading="lazy">
<br>
<img src="/assets/bezel/dial-gold.webp" alt="The theme Gold: light and warm" width="1200" height="750" loading="lazy">
<br>
<img src="/assets/bezel/themes.webp" alt="The theme menu" width="1200" height="750" loading="lazy">
<br>
<img src="/assets/bezel/dial-light.webp" alt="The theme Paper: light" width="1200" height="750" loading="lazy">

## What it does not do

No widgets for other apps, no automatic discovery of containers, no editing in the browser. If you need those, Homepage or Homarr are the better choice.

## Try it

With Go 1.24 or newer, and made-up data:

    git clone https://gitlab.com/niharokz/bezel.git && cd bezel
    go run ./cmd/bezel -config docs/demo.yml

Then open `http://localhost:4781`. For your own server there is a Docker image, and binaries for Linux.

* [Source](https://gitlab.com/niharokz/bezel)
* [Downloads](https://gitlab.com/niharokz/bezel/-/releases)
* [Write a plugin](https://gitlab.com/niharokz/bezel/-/blob/main/docs/plugins.md)
* [Copy on GitHub](https://github.com/niharokz/bezel)

Bezel is free and open source under the MIT licence.
