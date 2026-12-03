# HIWP Lobby TV: Weekly Announcements

Every week, an AI assistant takes the HIWP weekly announcements email and turns it into a slideshow for the lobby TV. The TV (an Amazon Fire TV Stick) always shows this web page:

**https://hebrewinstitute.github.io/hiwp-lobby-tv/**

The page lives in the GitHub repository **hebrewinstitute/hiwp-lobby-tv** (https://github.com/hebrewinstitute/hiwp-lobby-tv). When the assistant saves ("pushes") a new version there, the TV picks it up within about 10–20 minutes. Nobody has to touch the TV.

**Who reads what:**
- **Office staff:** read "Start here" below. It's a one-time setup, about 15 minutes, and then a 2-minute weekly routine.
- **The AI assistant:** follows Part 2 (weekly steps) and Part 3 (editing rules). It doesn't need anyone to explain them.

---

## Start here: office staff setup (one time)

This assumes you use **Claude** (claude.ai or the Claude app). Notes for other AI tools are at the end of this section.

### A. Things already done (no action needed)
- The GitHub repository and web page are set up and working.
- The **Claude GitHub App** is installed on the **hebrewinstitute** GitHub account, with access to `hiwp-lobby-tv`.
- The lobby Fire Stick points to the web address above.

### B. Connect your Claude to the HIWP GitHub repository

1. **Get into GitHub.** Choose one:
   - **Simplest: use the shul's GitHub account.** Sign in at https://github.com as **hebrewinstitute**. Ask whoever set this up for the password.
   - **Or use your own GitHub account** (free at https://github.com/signup). Then someone signed in as **hebrewinstitute** opens https://github.com/hebrewinstitute/hiwp-lobby-tv/settings/access, clicks **Add people**, and adds you. You'll get an email invitation; accept it.
2. **Link GitHub to Claude.** In Claude, go to **Settings → Connectors** (https://claude.ai/customize/connectors). Find **GitHub**, click **Connect**, sign in with the GitHub account from step 1, and click **Authorize**.
3. **Test it.** Start a new Claude chat and type:
   > Connect to the GitHub repository hebrewinstitute/hiwp-lobby-tv with push access and tell me what files are in it.

   Claude should list files such as `HANDOFF.md`, `slides.json` and `index.html`.
4. **If Claude says it can read the repository but can't push** (write to it), the Claude GitHub App doesn't cover it. Someone signed in as **hebrewinstitute** opens https://github.com/apps/claude/installations/select_target, chooses **hebrewinstitute**, and makes sure `hiwp-lobby-tv` is selected (**Only select repositories → hiwp-lobby-tv**, or All repositories). Then try step 3 again.

### C. Connect your Claude to the email

The weekly email comes from **office@hiwp.ccsend.com** (Constant Contact), with a subject like "HIWP Weekly Announcements for Dec 3 2026".

1. Make sure your own mailbox **receives** this email. If it doesn't, subscribe on the shul's mailing list, or have someone who gets it forward it to you each week.
2. In Claude, go to **Settings → Connectors** and connect **Gmail** (or **Microsoft 365 / Outlook** if that's what your office uses). Sign in with the mailbox that gets the email, and allow access.
3. **Test it.** In a Claude chat, type:
   > Find the most recent email from office@hiwp.ccsend.com with "Weekly Announcements" in the subject.

### D. Optional: let Claude see the email's pictures

Claude picks which flyers and photos go on the TV. Its own workspace usually can't open Constant Contact's images, so it chooses by where each image sits in the email. To let it actually look at them, install **Claude in Chrome** (the Claude browser extension) on your computer's Chrome. Keep that Chrome window open, not minimized, while Claude works.

---

## The weekly routine (office staff, about 2 minutes)

**Every Thursday afternoon,** after the announcements email arrives (usually around noon), start a new Claude chat and paste:

> Please update the HIWP lobby TV. Connect to the GitHub repository hebrewinstitute/hiwp-lobby-tv with push access, read HANDOFF.md there, and follow Part 2 and Part 3 exactly, using this week's "HIWP Weekly Announcements" email. Push the new page, confirm it's live, and give me a short report.

Then:
1. **Read Claude's report.** It lists what's on the slides, what it left out, and anything unclear.
2. **Check the TV page** about 20 minutes later. Open https://hebrewinstitute.github.io/hiwp-lobby-tv/ on your computer or phone and make sure it shows this week's parsha.
   - Move the mouse or tap the screen to show **Prev / Next / Pause / Faster / Slower**, so you can look through every slide quickly.
3. **Double-check the gold bar:** candle lighting and Havdalah times must match the email exactly.
4. **To fix something,** tell Claude in the same chat, for example "Havdalah is 5:13, not 5:12," or "Remove the book group slide." Ask it to rebuild and push again.

**Want it to run on its own?** In Claude, you can ask: "Make this a scheduled task every Thursday at 3:00 pm," using the same request text. You still check the result each week.

**If the email doesn't come** by Friday morning, the TV keeps showing last week's slides. Claude won't make up times. Forward the email to yourself once it arrives and run the routine.

### Using a different AI tool (not Claude)
The assistant needs to: read the email, run Python, and push to the GitHub repository. For tools that can't link GitHub directly, create a token while signed in as **hebrewinstitute**: **GitHub → Settings → Developer settings → Personal access tokens → Fine-grained tokens → Generate new token**. Choose **Only select repositories → hiwp-lobby-tv**, set **Repository permissions → Contents → Read and write**, and give it an expiration date. Treat the token like a password: never paste it into email or a document.

### The Fire TV Stick (only if it needs setting up again)

Do these steps on the Fire Stick with its remote:

1. **Keep it awake.** Go to **Settings → Display & Sounds → Screensaver → Start Time → Never**. Then go to **Settings → Preferences → Data Usage Monitoring** and turn **Still Watching** **Off**. On some models a 20-minute sleep timer stays on anyway. If the TV still goes to sleep, turn it off over ADB from a computer on the same Wi-Fi: `adb shell settings put secure sleep_timeout 0`.
2. **Install a browser to display the page.** Choose one:
   - **Simplest: Amazon Silk Browser** (from the Appstore). Open the TV URL, bookmark it, and make it full-screen. Its weakness: after a power outage, someone has to reopen it.
   - **Recommended: Fully Kiosk Browser.** It's made for signage. It can open on startup, show full-screen, and reload. For Fire OS it comes as an APK file, not from the Appstore. To install it, get the **Downloader** app from the Appstore, then enter the APK link from fully-kiosk.com. Set **Start URL** to the TV URL and turn on **Start on boot**. On newer sticks (Fire OS 8), start-on-boot needs a one-time ADB permission step; Fully Kiosk documents it at fully-kiosk.com/docs/en/faq/fire. Some kiosk features need a paid "PLUS" license.
3. Leave the TV on the page. The left and right arrows on the remote step through the slides by hand.

> **Privacy:** Anyone with the web address can read the page, including Member News. The address isn't listed anywhere, and the page asks search engines not to list it, but it isn't private.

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
| `slides.json` | This week's content | Agent, every week |
| `template.html` | Look and behavior of the TV page | Nobody (only for redesigns) |
| `build.py` | Checks `slides.json` and builds `index.html` | Nobody |
| `check_render.py` | Takes 1920×1080 screenshots of every slide and reports fit and timing | Nobody |
| `index.html` | The built page that gets published | Generated |
| `HANDOFF.md` | This document | |

---

## Part 2: Weekly runbook (the agent does this)

Work in a clone of `hebrewinstitute/hiwp-lobby-tv` (push to `main`). The email may come through a Gmail or an Outlook connector; use whichever is connected. Requires Python 3.10+ and Playwright (`pip install playwright && python -m playwright install chromium`).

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
8. **Confirm:** a minute or two after pushing, fetch `https://hebrewinstitute.github.io/hiwp-lobby-tv/slides.json` and check that `meta.source_email` names this week's email.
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
