# Tech Digest (Task 3)

## Job settings
- Job name: tech-digest
- Job ID: cdccdcdcd41b
- Schedule: `0 20 * * *` (every day 20:00, Europe/Istanbul)
- Delivery: Telegram (home channel)
- Model: nvidia/nemotron-3-ultra-550b-a55b:free (OpenRouter)

## What changed after the first run
I added a skip rule for old projects that only resurfaced on Hacker News, because the first digest included CapROS, a long-standing operating system with no new release.

## Known limitation
In the second run the model still printed some wrong publication dates and included items older than 72 hours, so dates must be checked manually.

## Final prompt
~~~
First run the date command to get today date. Curate a tech digest. My interests: AI agents, computer vision (image super-resolution), embedded systems. Use only these sources: Hacker News (https://news.ycombinator.com), GitHub Trending (https://github.com/trending), arXiv cs.CV and cs.AI (https://arxiv.org/list/cs.CV/recent, https://arxiv.org/list/cs.AI/recent), Hugging Face blog (https://huggingface.co/blog). Time window: only items published or released in the last 72 hours. For arXiv, use only the newest listing date. Skip rules: duplicates, press releases, generic AI hype, thin listicles, and old projects or websites that only resurfaced on Hacker News without a new release. Check all four sources and include at least one item from GitHub Trending or the Hugging Face blog if a relevant one exists. Select 5 to 8 items grouped by category. Each item has: title, link, publication date (YYYY-MM-DD), one-sentence summary, why it matters to me, source. Never invent titles, links, dates or facts; open each link before including it. If fewer than 5 items qualify, say so instead of adding old ones. Start with: Tech Digest - <today date>. Concise English.
~~~
