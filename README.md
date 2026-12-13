# নিউজ বাংলা — free news website

Static Bangla news site. Hosted free on Vercel, code on GitHub (nsnasir8686/news-bangla).

## Add a new news item
1. Put the photo in `images/` (e.g. `images/my-news.jpg`).
2. Add an entry at the TOP of `articles` in `data.json`:
   slug (english, hyphens), category (বাংলাদেশ/বিশ্ব/আন্তর্জাতিক/রাজনীতি/অর্থনীতি/খেলাধুলা/বিনোদন/মতামত/ভিডিও), headline, date (Bangla),
   image (`images/my-news.jpg`), summary, body (list of Bangla paragraphs).
3. Run `python3 build.py` — regenerates `index.html` + `news/<slug>.html`.
4. Commit + push to GitHub; Vercel auto-deploys. Article link: `<site>/news/<slug>`
   — paste that link in the Facebook post comment.
