# HIWP Lobby TV: Weekly Announcements Agent

This document hands off a weekly job. Each week, an agent takes the Hebrew Institute of White Plains (HIWP) weekly announcements email, turns it into a set of TV "pages," and publishes them. The lobby TV (an Amazon Fire TV Stick) then shows them on a loop.

Part 1 is a one-time setup for a person. Part 2 is the weekly runbook for the agent. Part 3 lists the editorial rules the agent must follow.

---

## How it works

```
 Thursday: HIWP email  ──►  agent writes slides.json  ──►  build.py makes index.html
                                                               │
                           check_render.py screenshots ◄───────┤  (agent checks every slide)
                                                               ▼
                                   git push to GitHub Pages (one fixed URL)
                                                               │
 Lobby TV (Fire Stick browser, always open on that URL) ◄──────┘  picks up new version by itself
```

- **The display is a web page, not PowerPoint.** The Fire Stick can't run PowerPoint, and a slideshow file would need someone to load it by hand every week. Instead, a browser on the Fire Stick stays open on one URL that never changes. The agent replaces the page behind that URL each week. Nobody has to touch the TV.
- **The page cycles through the slides on its own.** Each slide stays up for `4.8 s + 0.32 s × words`, but never less than 8 s or more than 32 s. A gold bar along the bottom of every slide shows candle lighting, latest Shma and Havdalah. At the end of each loop (after at least 10 minutes), the page reloads if a newer version is online. If the internet is down, it keeps showing what it has.
- **The agent only edits `slides.json`.** `template.html` contains all of the design. `build.py` checks the JSON and inserts it into the template.

### Files in this kit

| File | Purpose | Who edits it |
|---|---|---|
| `slides.json` | This week's content (example: the Nov 19, 2026 email) | Agent, every week |
| `template.html` | Look and behavior of the TV page | Nobody (only for redesigns) |
| `build.py` | Checks `slides.json` and builds `index.html` | Nobody |
| `check_render.py` | Takes 1920×1080 screenshots of every slide and reports fit and timing | Nobody |
| `index.html` | The built page that gets published | Generated |
| `HANDOFF.md` | This document | |

---

## Part 1: One-time setup (a person does this once)

### 1a. Hosting: GitHub Pages (free)

1. Create a GitHub repository, for example `hiwp-lobby-tv`. Put every file from this kit in it.
2. In the repository, go to **Settings → Pages → Build and deployment**. Choose **Deploy from a branch**, branch `main`, folder `/ (root)`.
3. After a minute, the page is live at `https://<github-user>.github.io/hiwp-lobby-tv/`. This is the **TV URL**. Write it down.
   *Optional, recommended:* give it a shul address such as `tv.hiwp.org`. At the hiwp.org domain registrar, add a DNS record `CNAME  tv  →  <github-user>.github.io`. Then in **Settings → Pages → Custom domain**, enter `tv.hiwp.org` and tick **Enforce HTTPS** once it's offered. This only adds a new subdomain; the main hiwp.org website (ShulCloud) is not touched.
   *Why not a page on hiwp.org itself?* The main site runs on ShulCloud, which builds pages inside its own template and has no way for an agent to upload a file automatically. A separate subdomain keeps the TV page standalone, and the agent can update it with a simple `git push`.
4. Give the agent push access to this repository, through a GitHub connector or a token with `contents: write` on this repository only.

> **Privacy:** Anyone who has the URL can read the page. The page includes Member News (names, refuah shelemah lists). The Pages URL isn't listed anywhere, but it isn't private. If the shul wants it private, a paid GitHub plan or another host with access control is needed. The Fire Stick must still be able to open the URL without logging in.

### 1b. The Fire TV Stick

Do these steps on the Fire Stick with its remote:

1. **Keep it awake.** Go to **Settings → Display & Sounds → Screensaver → Start Time → Never**. Then go to **Settings → Preferences → Data Usage Monitoring** and turn **Still Watching** **Off**. On some models a 20-minute sleep timer stays on anyway. If the TV still goes to sleep, turn it off over ADB from a computer on the same Wi-Fi: `adb shell settings put secure sleep_timeout 0`.
2. **Install a browser to display the page.** Choose one:
   - **Simplest: Amazon Silk Browser** (from the Appstore). Open the TV URL, bookmark it, and make it full-screen. Its weakness: after a power outage, someone has to reopen it.
   - **Recommended: Fully Kiosk Browser.** It's made for signage. It can open on startup, show full-screen, and reload. For Fire OS it comes as an APK file, not from the Appstore. To install it, get the **Downloader** app from the Appstore, then enter the APK link from fully-kiosk.com. Set **Start URL** to the TV URL and turn on **Start on boot**. On newer sticks (Fire OS 8), start-on-boot needs a one-time ADB permission step; Fully Kiosk documents it at fully-kiosk.com/docs/en/faq/fire. Some kiosk features need a paid "PLUS" license.
3. Leave the TV on the page. The left and right arrows on the remote step through the slides by hand.

### 1c. Give the agent the email

The agent needs read access to a Gmail inbox that gets **office@hiwp.ccsend.com**. Either connect the agent's Gmail tool to an account that is subscribed, or set up a Gmail filter there that forwards those emails to the agent operator's inbox.

### 1d. Schedule

The email usually arrives **Thursday around noon Eastern**. Schedule the agent for **Thursday 3:00 pm**. Add a **Friday 10:00 am** backup run that only does something if Thursday's run didn't publish.

---

## Part 2: Weekly runbook (the agent does this)

Work in a clone of the repository. Requires Python 3.10+ and Playwright (`pip install playwright && python -m playwright install chromium`).

1. **Find the email.** Gmail search: `from:office@hiwp.ccsend.com subject:"Weekly Announcements" newer_than:8d`
   - Use the newest match. Its subject looks like "HIWP Weekly Announcements for November 19 2026".
   - Ignore the **"Monday Blast"** emails from the same sender. They are a separate mailing.
   - **If there's no new email**, don't publish anything. Don't reuse last week's times as if they were this week's. Tell the human contact that the email hasn't arrived and the TV still shows last week. The Friday backup run then tries again.
2. **Read the whole email** in plain text (Gmail `get_thread`). Previews and snippets cut off the content.
3. **Write `slides.json`** following Part 3. Start from last week's file for the structure, but replace every value. Don't carry over any time or event.
4. **Build:** `python build.py`. Fix any `ERROR`. Take `WARNING`s seriously.
5. **Check:** `python check_render.py`. Then **look at every screenshot** in `shots/`. The script fails if a slide overflows or its text had to shrink below 80%. In that case, split the slide or cut words. Also check by eye that no row wraps badly and that the gold bar is correct.
6. **Proofread against the email.** Check every time, date, price and name one more time. A wrong Havdalah or candle-lighting time is the worst possible mistake.
7. **Publish:** commit `slides.json` and `index.html`. Use the commit message `Week of <parsha>: <date of email>`. Push to `main`. GitHub Pages updates within a few minutes, and the TV picks up the change at the end of its next loop.
8. **Confirm:** fetch the TV URL and check that it contains this week's parsha name.
9. **Report** to the human contact in a few lines: which parsha, how many slides, how long one loop takes, what you left out and why, and anything unclear.

Don't commit `shots/`; add it to `.gitignore`.

---

## Part 3: Editorial rules (how to turn the email into TV pages)

People see the TV while walking through a lobby, from several feet away. Each slide gets about 8–32 seconds, so write like a sign, not like an email.

### Always show (gold bar, `meta.always`)
- **Candle Lighting** (Fri time), **Latest Shma** (Sat time), **Havdalah** (Sat time), using the exact times from the email's Shabbat schedule.
- On Yom Tov weeks, add the Yom Tov candle-lighting and end times. Keep the bar to 4 items at most.
- `meta.week_label` = the parsha, e.g. "Parshat Vayetze" (or the holiday name).

### Leave out
- All links, URLs, "Click here," "RSVP here," sign-up and volunteer forms. `build.py` refuses the file if any are left.
- Email addresses. Instead, write "Contact *Name*" or "speak with *Name*." The office phone number (914-948-3095) is fine.
- Items that only ask people to sign up or volunteer online (e.g. "Kiddush to Go: sign up to deliver"), unless they include an actual event people can come to.
- The footer, the unsubscribe text, the "Questions? Email the gabbai" line, and Zoom/virtual links (keep the word "virtual").
- **Any event whose date has already passed** by the day the email is published. The display runs from Thursday to the next Thursday.

### Keep
- The full Shabbat schedule, youth groups, weekday minyanim and Torah classes.
- Every upcoming event: what, when, where, cost, who to contact, and what makes it appealing (food, activities, speaker).
- Member news (welcomes, mazal tovs, refuah shelemah with Hebrew names, condolences if any), exactly as the email words names.
- "Meet Our Members," shortened to 2–3 sentences in the third person.
- Thrift shop hours and the "Support HIWP" options, combined on one slide.

### Graphics
The email's pictures are hosted at `https://files.constantcontact.com/...`. The TV loads them straight from there; nothing is downloaded or stored.

- **Finding them:** read the email with `get_thread` and `messageFormat: FULL_CONTENT`. In the `htmlBody`, collect every `<img src="https://files.constantcontact.com/...">`. Skip `imgssl.constantcontact.com` (spacers and the Constant Contact logo). Match each image to the section it appears next to.
- **Header logo:** the first, wide image is the HIWP logo. Put its URL in `meta.logo`. It is usually the same file every week, but take it from the email anyway.
- **Use** (`"image": {"src": "<url>", "alt": "<short description>"}` on the slide):
  - event flyers and artwork for a specific upcoming event
  - speaker and member photos
  - large photos of a place (e.g. the Met)
- **Don't use:**
  - images for things removed under "Leave out" (e.g. Kiddush to Go)
  - flyers for a whole series that mostly list future dates
  - generic stock pictures (an open book, a menorah photo under a "Chanukah is coming" heading)
  - small clip art under about 300 px wide. The page will not enlarge any image past 1.6× its real size, so small images look tiny.
- **One graphic per slide.** If two events share a slide and each has a flyer, give each event its own slide. When a slide has a graphic, use `columns: 1`; the graphic takes the right-hand third.
- **Keep the slide's own text when there's a flyer.** Flyers are too small to read from across the lobby, and some may not load. Do trim repeated details, since the slide gets narrower.
- **If a graphic doesn't load** (no internet, image removed), that slide shows text only, full width. `check_render.py` reports `[image failed to load]` when your own environment can't reach Constant Contact. That's normal; it does not mean the TV can't.
- If you can view the images (e.g. via a browser tool), look at each one before choosing. If you can't, decide from the alt text, file size and where the image sits in the email. List your image choices in the weekly report so the human can check them.

### Business sponsor ad (required every week)
Sponsors pay to be in the email, so their ad is always shown on the TV.
- It is near the end of the email, under "Business Sponsor of the Week," usually a wide image.
- Make it the **last slide**, with `"layout": "full"` on its image, so the ad fills the slide under a short title:
  `{"id": "sponsor", "kicker": "Business Sponsor of the Week", "title": "Thank You, <Sponsor Name>!", "seconds": 12, "image": {"src": "<ad url>", "alt": "<Sponsor> ad", "layout": "full"}, "blocks": [{"type": "text", "text": "We are grateful for the support of our HIWP business sponsors. Please patronize them!"}]}`
- Use the sponsor's name as printed in the ad. If the name can't be read, title it "Thank You to Our Business Sponsor".
- If there is more than one sponsor ad, give each its own slide.
- Never crop, edit or cover the ad.

### Slide order
1. Shabbat schedule (with youth groups) → 2. Weekday minyanim → 3. Torah classes → 4. Events in date order, soonest first → 5. Member news → 6. Meet our members → 7. Thrift shop / Support HIWP → 8. Business sponsor ad(s).

### Slide size
- One topic per slide. Each slide should give everything people need for that topic.
- Aim for **40–85 words** a slide (title included). Over about 90, split the slide in two. When you split, use the same title with "(1 of 2)" and "(2 of 2)", and split at a natural break (by day, or by event).
- Two small events in the same week, or of the same kind, can share a slide (`columns: 2`, one event per column).
- Aim for **10–15 slides**, and a full loop of about **4–6 minutes**.
- Keep the shul's spellings (Shacharit, Minchah, Havdalah/Havdala, Chanukah/Hanukkah) as the email uses them.
- Write times as "9:00 am" and "4:16 pm". Write date ranges with an en-dash: "10:00 am – 12:00 pm".

### Fixing up slides
- The page sizes text on its own. A crowded slide shrinks to fit. A slide with lots of empty space grows its text, up to 140%, as long as about 12% of the space stays free. Titles grow by at most 10%, so large body text doesn't sit under a huge title. The `scale` column in the `check_render.py` report shows the result: above 1.00 means the text grew, below means it shrank.
- If a slide shrank (scale < 0.8 in the report) or overflows, cut words before splitting.
- Don't pad a short slide to fill it, and don't merge slides only to fill space. A short slide just gets bigger text.
- If a schedule row wraps, shorten its `note`.
- Set `"seconds": N` on a slide only when the automatic time is clearly wrong, for example a dense schedule people study.

---

## `slides.json` format

```json
{
 "meta": {
  "org": "Hebrew Institute of White Plains",
  "week_label": "Parshat Vayetze",
  "source_email": "HIWP Weekly Announcements for November 19 2026",
  "logo": "https://files.constantcontact.com/...",   // optional header logo; text name is shown if it fails
  "always": [ {"label": "Candle Lighting", "value": "Fri 4:16 pm"},
              {"label": "Havdalah", "value": "Sat 5:16 pm"} ],
  "timing": {"base_seconds": 4.8, "seconds_per_word": 0.32, "min_seconds": 8, "max_seconds": 32}
 },
 "slides": [
  {
   "id": "shabbat-schedule",            // short unique slug
   "kicker": "Friday, Nov 20 – Shabbat, Nov 21",   // optional gold line above title
   "title": "Shabbat Schedule · Parshat Vayetze",
   "short_title": "Shabbat Schedule",     // optional: shorter name used in the "Up next" line
   "columns": 2,                        // 1 or 2; with 2, every block needs "col": 1 or 2
   "seconds": 30,                       // optional override of the automatic time
   "image": {"src": "https://files.constantcontact.com/...", "alt": "Event flyer"},  // optional
   "blocks": [ ...see below... ]
  }
 ]
}
```

Block types (`heading` is optional on all of them):

| type | fields | use for |
|---|---|---|
| `schedule` | `rows: [{time, label, note?, highlight?}]` | Times, prices, hours. `highlight: true` makes the row gold (candles, Havdalah, changed times). |
| `event` | `title`, `when?`, `where?`, `text?` (string or list), `cost?` | An event card |
| `text` | `text` (string or list of paragraphs) | Descriptions, member news |
| `list` | `items: [..]` | Short bullet points |

`slides.json` is plain JSON. The `//` comments above are only explanations; don't put comments in the real file.

## Previewing the deck
Open `index.html` in a browser on a computer or phone. Move the mouse or tap the screen to show the controls at the top: **Prev**, **Pause/Play**, **Next**, **Slower** and **Faster** (0.5× to 5×). They hide again after 4 seconds without movement. Keyboard: ← and → step through slides, + and − change speed, Space pauses. The TV only has a remote, so the controls never appear there, and changing the speed affects only that browser. The left and right buttons on the TV remote still step through slides.

Under the gold bar, every slide shows **"Up next"** with the next slide's title. If a title is too long for that space, add a shorter `"short_title"` to that slide; it's used only for "Up next".

## Testing tips
- `index.html?slide=3` shows slide 3 alone and keeps it on screen (this is what `check_render.py` uses).
- `index.html?speed=10` runs the loop 10× faster to preview the whole rotation.
- Open `index.html` straight from disk in a browser; it needs no server.
