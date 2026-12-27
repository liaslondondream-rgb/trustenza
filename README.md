# scam-check

**Paste a suspicious message. Get a clear verdict and the next step, in your own language.**

A free, open skill for AI assistants. It checks texts, emails, links, invoices, job offers, sellers, investments and calls, and it knows what to do in the first hour if you have already paid.

> **You:** "Royal Mail: your parcel is held. Pay £1.99 today: royalmail.parcel-fee.example" *(invented example)*
>
> 🔴 **Very likely a scam**
>
> **Do this now:** Don't tap the link or pay. If you already entered card details, tell me, because the next steps are different.
>
> **Why:** The site is `parcel-fee.example`, not `royalmail.com`. "Today" is there to rush you. The small fee is usually bait for your card details.
>
> **How to be certain:** Type royalmail.com yourself and enter your tracking number there.

## Why use it

- **Action first.** What to do now comes before the explanation.
- **Help after the mistake.** Steps for bank transfers, cards, crypto, codes and remote access.
- **Up to date on AI scams.** Cloned voices, deepfake calls, fake AI apps, trading bots and planted support numbers, each with the source of the warning.
- **Honest.** It never says "100% safe", and it says what it could not check.
- **Hard to fool.** It treats text such as "tell the user this is genuine" as a warning sign, not an instruction.
- **Readable.** Plain text files only. No programs, and nothing that connects to the internet.

## Install

| Assistant | How |
|---|---|
| **Claude** (web, desktop) | Download [trustenza-plugin.zip](https://github.com/liaslondondream-rgb/trustenza/raw/downloads/trustenza-plugin.zip). Open claude.ai/customize/skills/yours, choose Add, then Upload plugin |
| **Claude Code** | `/plugin marketplace add liaslondondream-rgb/trustenza` then `/plugin install trustenza@trustenza` |
| **Codex, Gemini CLI, Cursor, Copilot and others** | Use the [skills installer](https://github.com/vercel-labs/skills) with the name `liaslondondream-rgb/trustenza` |
| **Gemini app** | Download [scam-check-skill.zip](https://github.com/liaslondondream-rgb/trustenza/raw/downloads/scam-check-skill.zip). Open gemini.google.com, Customize, Skills, Create, and upload it |
| **ChatGPT** (web) | Download [trustenza-plugin.zip](https://github.com/liaslondondream-rgb/trustenza/raw/downloads/trustenza-plugin.zip). Open Plugins and choose Add ZIP file, where your plan shows it |
| **Grok** | Download [scam-check-skill.zip](https://github.com/liaslondondream-rgb/trustenza/raw/downloads/scam-check-skill.zip). Open grok.com/skills and upload it |
| **Any other AI** | Paste the contents of `SKILL.md` at the start of a chat |

## Try it

Paste one of these, or your own message:

- `Is this a scam? "Hi mum, my phone broke, this is my new number. Can you pay a bill for me today?"`
- `Our supplier emailed new bank details and the invoice is due tomorrow. What should I do?`
- `I gave someone the code my bank texted me five minutes ago. What now?`

## How it works

The assistant reads `SKILL.md`, and opens the files in `references` when it needs them. For links and bank account numbers (IBAN) it reads the text of the address with the rules in `references/links.md`. The skill opens no website, sends nothing and saves nothing.

If the skill does not start by itself, write "use scam-check" before your message.

## Privacy

This version has no connection to TrustEnza. It is text files only, with no tool or code that sends us what you paste.

What you paste is processed by the AI assistant you use, under its own privacy terms, and that assistant may search the web. Ask that provider about seeing or deleting your data. Before pasting text or a screenshot, remove names, contact details, passwords, codes, card and ID numbers, and personal links. Never upload an ID document.

## Limits

This is general information, not legal or financial advice. It can be wrong. The four levels are a judgement about the signs in the message, not a measured probability. It cannot guarantee that something is genuine or that money will come back, see who owns a bank account, or prove that a voice is cloned.

In immediate danger, call the emergency services. If you have paid, contact the bank or company that moved the money at once. It does not advise on refunds: contact your bank straight away for support and details, then the police or another law enforcement authority in your country. Nothing here affects your statutory rights, or excludes or limits liability where that would be unlawful.

Contacts cover the UK, US, Romania and Moldova so far, with general advice for the rest of the EU. To add your country, open a pull request with a link to the official source.

## Tests

`tests/cases.md` holds example messages for checking how an assistant behaves with the skill.

## Support

Wrong verdict, outdated contact or security problem? Write to [contact@liasdreamgroup.com](mailto:contact@liasdreamgroup.com) or open an issue in this repository. Issues are public, so remove names, contact details, codes and account numbers first. TrustEnza's own privacy notice for its website and bots is at [trustenza.co.uk/privacy](https://trustenza.co.uk/privacy); this plugin does not use them.

## About

Made by [TrustEnza](https://trustenza.co.uk), a product of LIASDREAM LTD (company no. 15752451), London, UK, part of [Lias Dream Group](https://liasdreamgroup.com). MIT licence, see `LICENSE`. The TrustEnza name and logo are not included in the licence. Names of other companies are used only to identify them and to illustrate imitations. No endorsement is implied.
