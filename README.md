# Unstuck & Unstoppable: the website

The landing page and the pages it links to. Every push to `main` checks the site and publishes it to GitHub Pages, usually within a minute.

| File in `site/` | What it is |
| --- | --- |
| `index.html` | The landing page |
| `privacy.html` | The privacy notice |
| `terms.html` | The terms |
| `welcome.html` | The "You're in" page Stripe sends people to after paying (hidden from search engines) |
| `workshop.ics` | The "add to calendar" file for the free workshop on 21 January |
| `share.png` | The picture people see when the link is shared (LinkedIn, WhatsApp, Instagram). It names the 21 January workshop, so swap it after the workshop |
| `favicon.png`, `apple-touch-icon.png` | The icon in browser tabs and on phone home screens |

## Making a change

Edit a file in `site/`, commit, and push to `main`. The **Actions** tab shows the deploy, and the live address is on the finished run.

To try a change first, open a pull request: the check runs, but nothing is published until it's merged.

## What the check does

`scripts/check_site.py` runs before every deploy. You can run it yourself with `python3 scripts/check_site.py`.

- **It stops the deploy** if a page links to a file that isn't there, or if an em or en dash has crept in.
- **It warns, but still deploys,** for things to fill in before you send people to the page: highlighted placeholders in the privacy notice, terms and welcome page, an empty Kit form URL, or the example Cal.com link. The warnings show on the run's summary page.

## Settings that live in the landing page

Near the bottom of `site/index.html` there's a setup block (`CONFIG`) with your Cal.com link, both Kit form URLs, the workshop date, and `callsOpen`: the moment the page swaps "Join the pilot waitlist" for "Book a discovery call" (09:00 UK on 22 January).

Until a Kit form URL is filled in, that form tells people sign-ups aren't open yet, so nobody thinks they've signed up when they haven't.

## Your photo

Save it as `site/ashley.jpg` (square, at least 400 by 400) and push. Until then, the page shows your initials.

## Sharing the link

`share.png` is set in the page's `og:image` and `og:url` tags with the full GitHub Pages address. If you move to your own domain, change those two addresses too. LinkedIn caches previews: after changing the picture, paste the link into its Post Inspector to refresh it.

## Your own domain

When you have one: **Settings**, **Pages**, **Custom domain**, then add the DNS records GitHub shows you, and tick **Enforce HTTPS** once it's offered.
