# Writing guide for new articles

## What to write
- Evergreen explainers: "What is…", "How to…", "Why does…". Still true and useful in five years.
- Four subjects, taken in turn: Technology, Business, Psychology, Cognition.
- Take the first unticked topic in `TOPICS.md`. Never repeat a published article.

## Safe for everyone
- Suitable for any age, country, culture or belief. No politics, religion, violence, sexual content, or jokes about groups of people.
- No medical, legal, tax or investment advice. Psychology pieces explain everyday behaviour and never diagnose. If a topic gets near mental health, say plainly that it is general information.
- No brand promotion, no affiliate links, no news, prices or version numbers that will date.
- Use examples that work worldwide. Explain any local term. Use metric units.

## Facts
- Search for sources before writing. At least 3, preferring original studies, universities, standards bodies and official documentation.
- Only state a number, date, name or finding that a source seen during research confirms. If it can't be confirmed, leave it out. Never invent a source, quote or link.
- Say how strong the evidence is, and include a "Limits of the evidence" or "Where this doesn't work" section.
- Use your own words. No copied passages.
- Never invent personal experience for Esra ("when I worked at…").

## Style
- 700 to 1,400 words. Plain English, short paragraphs, contractions. Open with a concrete situation, not a definition.
- Every section must earn its place: something the reader can understand, decide or do.
- Avoid: "in today's fast-paced world", "delve", "unlock", "game-changer", "it's not X, it's Y", rule-of-three padding, and closing summaries that repeat the article.

## Format
A draft is `drafts/SLUG.html`: a JSON comment (`title`, `dek`, `category`, `art`), then the body.
- `art` is the inside of a 240×160 SVG in `#2f585d`, a simple drawing of the idea.
- Text goes in `<article class="wrap">`, wide figures in `<div class="wide"><figure class="info">`. Copy the structure of a published article.
- One useful figure or table at most two. It must be readable on a phone.
- Cite with `<sup><a href="#r1">1</a></sup>`, and list sources in `<ol class="refs">`.
- Run `python3 _automation/articles.py check SLUG`, then preview at 1280 and 375 pixels wide.

## Approval
Nothing goes on `main` until Esra approves that article by name or clearly refers to it. "Publish" approves only the drafts it refers to.
