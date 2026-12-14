# Morning Briefing (Task 2)

## Job settings
- Platform: Hermes Agent (Docker), model nvidia/nemotron-3-ultra-550b-a55b:free (OpenRouter)
- Job name: morning-briefing
- Job ID: a48b747a88fd
- Schedule: `0 8 * * 1-5` (weekdays 08:00, Europe/Istanbul)
- Delivery: Telegram (home channel)
- Manual trigger: `hermes cron run a48b747a88fd`

## Prompt
~~~
First run the date command to get today's date. Then search the web for news about 'AI agents and open-source LLMs' published in the last 72 hours. Pick the top 3 stories. Open each page and verify its publication date before including it. Prefer original sources over aggregators. Reject anything older than 72 hours or without a clear date. Never invent dates, titles, links or facts. If you find fewer than 3 valid stories, say so. Format each story as: number and title; date (YYYY-MM-DD) and source; 2-sentence summary; link. Start with the line 'Morning Briefing - <today's date>'. Plain, concise, professional English. No intro or closing text.
~~~
