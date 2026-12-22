# Changelog

Grouped by day of release (Singapore time). The site deploys on every merge to `main`. Bot changes go live after a restart on the VPS.

## 0.6: map first

### Mass times
- **Christmas times are right again for the parishes myCatholicSG refiled.** It moved parishes to new record names and stopped updating the old ones, which we kept reading: St Ignatius and St Anne had no Christmas Masses at all. The import now reads each parish's newest full record, and every page of the list.
- **Daily refreshes reach the site again.** Vercel was skipping data-only commits while the site served the copy from its last deploy, so times were frozen from 30 November.

### Search
- **A full-screen search page** (the left panel on a wide screen), like a map app: before you type, My location, Mass on the way and recent places; as you type, churches by name at once, then places from OneMap, with what you typed in bold and tidy addresses.
- **Faster:** a postal code searches at once, anything else after 150ms (was 250ms); an older request is cancelled when you type on; answers are cached, so typing back is instant. Arrow keys and Enter work; Back or Esc closes it.

### Answer, quieter
- The leave line is just "Leave in 32 min" (or "Leave by …"); the other Masses fold behind "3 more Masses you can make"; the source line drops "please confirm feast days".
- Folded on a phone, the answer is the same row as folded home: a grey tile (time · church, when to leave) and Navigate, 56px, same corners.

### Desktop
- **A panel down the left instead of a sheet** on wide screens (900px and up: desktop, landscape tablets). Home: wordmark, search, Mass / Adoration / Confession, Now and Nearest Mass. Answer: the from bar and the whole answer, scrolling inside. The map frames its pins to the right of the panel; phones are unchanged.

### What's new
- **A one-time sheet on the map**: three short steps (pins show the next Mass, one tap to the Mass you can make, plan ahead or pick another). Returning visitors see "MassGoWhere has a new look", first-timers a welcome. Skippable, shown once, never on a shared answer link.

### Home
- **The map is the home screen.** Every church shows its next Mass in the next 12 hours; churches with nothing soon are small grey dots, and any pin opens its card. Chips switch the labels between Mass, Adoration and Confession.
- **One button: Nearest Mass** (or Nearest open room, Nearest Confession). "Now ▾" next to it sets the time, plus Sunday or Sunset, time of day and language as filter chips.
- **Search a place** sits on top of the map, with "Catch a Mass on the way" in its sheet. How it works, the theme, Telegram and feedback are behind (i).
- **Catch a Mass on the way** is back on the map home screen as a direct link, so the trip feature is visible without opening place search.
- The step-by-step home and the other layouts stay available behind `?preview=1`.

### Answer page
- **The map on top, the answer in a sheet over it:** the time, the church, "Leave in 32 min" and the trip, then Navigate.
- **The other Masses you can make are cards under Navigate.** Tapping one makes it the answer and its pin the dark one. The nearest church gets a "Nearest" tag.
- Time, filters and travel mode change in place, from the sheet. Where from and Mass / Adoration / Confession change from the bar over the map.
- Adoration and Confession answers use the same layout.

### Look
- The season colour now fills only the one action (Find, Navigate, Set) and the season mark. Chosen things are ink; pins are ink and grey.
- New icons: the filled location arrow, and a turn arrow in a diamond for Navigate.

## 0.5: 2 Oct 2026 (this tester round)

### Data
- **Mass times now come from myCatholicSG's live database** (`prod-sg`). The daily refresh had been reading an old copy that stopped updating on 3 July. Six parishes had changed since, e.g. St Michael's Saturday Mass moved from 6:30 to 7:30am, and OLPS added a Thursday 6:30am Mass. (#25)
- **This week's bulletin for every church, read daily.**
  - Each parish's newest bulletin comes from myCatholicSG, or from the parish website when it isn't there; 31 of 32 are current.
  - Each new bulletin is read once for one-off Mass changes and events; Mass times are never changed.
  - The church page has a bulletin card. (#26)
- **A photo for all 32 churches**, with credits and small thumbnails. (#26)

### Answer page
- **A map under the answer**, centred on you:
  - Each church pin is labelled with the next Mass you can make there.
  - Our pick is dark, churches in the list are lighter, and other nearby churches are grey. A grey pin's card says why it isn't listed: its Mass is later, or the trip is longer.
  - Two fingers move the map, so scrolling the page doesn't get stuck. (#16, #17, #22, #23)
- **A small photo of the church beside the time**; tap it to see it full size, with the photo credit. (#20, #21)
- **Leave times are clearer.**
  - The headline is always "Leave by <latest time>". A planned trip adds "Leaving at X gets you there by Y".
  - Trip times say "away" or "walk", and never "0 min". (#16, #20)
- **The leave-time bar is one button**, "Leaving now · Change", instead of arrows. (#16)
- **A note appears only when a Mass isn't on the parish website.** It used to be a general caution on every answer. (#16)

### Sunday and Sunset Mass
- **"Sunday or Sunset Mass" replaces "Weekend Mass"**, and Saturday Masses from 4pm are marked **Sunset** on the answer, the list and church pages. (#19)
- **Telegram bot:** a "Sunday or Sunset Mass" button under every answer, and Sunset Masses labelled. (#19; needs a bot restart)

### Home
- **The last step, "Which Mass?", uses big cards like the other steps:** Any Mass, Sunday or Sunset Mass, Morning, Lunchtime, Evening. Tapping one searches straight away. Language is set just above the cards. (#22, #24)
- **Less repeated text.** The small descriptions under options that repeated the label are gone, and so is the summary line above the last step. "How does this work?" is now a plain link. (#16, #20)
- **"Why I built this" is gone** from the footer. (#24)
- **The season label in the header is shorter**, e.g. "Ordinary Time". (#16)

### Church page
- **Mass times are one row per day**, with the times side by side and the language or place underneath. (#18)
- **A shorter page.** Parish events are folded away with the other extras, and there are fewer repeated "check with the parish" notes. (#16, #20)

### Catch a Mass on the way
- **Clearer map and answer.** No straight dashed line on the map, pins show Mass times, and the other options say "7:39am at Orchard MRT". (#16)

### Look and feel
- **No outlines.** Fields, dropdowns, chips and lists use soft filled backgrounds, and a chosen option is tinted instead of ringed. (#22)

## 0.4: 1 Oct 2026
- **Home is a step-by-step wizard:** what, from where, when, how, which Mass.
- **Find an open Adoration room or Confession near you.** Adoration room hours were hand-checked from parish websites.
- **Church pages carry everything the parish website says:**
  - Adoration, Confession, public-holiday Masses, changes to the usual Masses, events, getting there, sacraments, groups, contact.
  - Masses the parish has cancelled are marked.
  - Times from the parish website appear next to myCatholicSG's, with a marker when only one source lists a time.
- **Church photos** from Wikimedia Commons, Flickr and parish websites, with credits.
- **Mass language option on home**, and parish text rewritten for visitors.
- **The churches list shows every church**, with filters behind a toggle.
- **Light mode by default**, with a switch in the header.
- **Padre Pio quote on the home page.**
- **Catch a Mass on the way, simplified** to three times: leave by, Mass, reach your destination.
- **Explanations sit behind a tap**, with one main action per screen.

## 0.3: 30 Sep 2026
- **"Catch a Mass on the way":** from A to B, the Mass that adds least to your trip, optionally arriving by a set time.
- **Feedback** from the website footer and the bot's `/feedback`, straight to the owner on Telegram.
- **Answers appear once**, without jumping from an estimate to live times in most cases.
- **Back to arriving 5 minutes early**, with a note that it's time to prepare for Mass.
- **Rush-hour driving times.**
- **A monthly parish-website check** reads the latest bulletin too.

## 0.2: 29 Sep 2026
- **Moved to massgowhere.com.**
- **Plan ahead:** a leave time up to a week away.
- **Time-of-day filter** (morning, lunchtime, evening).
- **A browsable "All churches"** map and list with filters.
- **Walk instead of the bus** when a church is that close.
- **Full-colour street map.**
- **Design pass:** season colours, live leave-by countdown, motion, home-screen icon.
- **Metrics:** Vercel Web Analytics on the site, `/stats` in the bot.

## 0.1: 28 Sep 2026
- **First version:**
  - The Mass you can still make from where you are, by bus & MRT, car or on foot.
  - Real travel times from OneMap.
  - myCatholicSG schedules, refreshed daily.
  - `/api/next`, shared by the website and the Telegram bot.
- **Telegram bot @massgowherebot.**
- **Nearest Mass button in the daily gospel bot.**
