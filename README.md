# Human-first skills

Skills for working with AI without handing over your judgement.

These come out of a year of building AI design tools, and from one hard lesson: when you stop doubting, you start delegating, usually without noticing. These skills put the doubting back where it belongs, with the person.

The stance is **humans at the helm**: you set the course, make the calls, and own the result while the agent does more of the work.

Shared at *The System Is the Prompt*, Paris, 9 December 2026.

## The skills

| Skill | What it does |
|---|---|
| [Humans at the helm](skills/humans-at-the-helm/SKILL.md) | Asks for your intent and how you want to work, then flags certainty, asks you to explain changes back before they ship, breaks loops after three rounds, and keeps a log of who decided what. |
| [Grounding and clarity](skills/grounding-and-clarity/SKILL.md) | Keeps the work tied to your goal. Sets scope and what "done" means, sorts new issues into blockers, decisions and follow-ups, explains things in plain language, and stops expanding once the job is done. |
| [Human-first skill audit](skills/human-first-skill-audit/SKILL.md) | Reads your own skill files the way a person would and reports what's hard to follow: jargon, machine shorthand, long sentences, repeated or clashing rules. Includes a small reading-level script. It reports problems and never edits. |

The first two work alone or together. Humans at the helm owns your intent and how you want to work; Grounding and clarity owns scope and plain language. The audit is for anyone writing skills of their own.

## How to use them

### In Claude

1. Download the skill's `.zip` from the [`downloads`](downloads/) folder. On GitHub, open the file and click **Download raw file**.
2. In Claude's settings, find **Skills** and upload the zip.
3. Ask for it by name ("use Humans at the helm"), or just start a multi-step build and Claude will pick it up.

### Anywhere else

Each skill is a plain text file. Open the `SKILL.md`, copy it, and paste it at the start of a conversation with any AI tool, or add it to your project's instructions or system prompt.

### Download everything

Click the green **Code** button at the top of this page, then **Download ZIP**. You don't need a GitHub account.

## Try it, then tell me

These are working tools, not finished ones. The three-round loop breaker, for example, is a starting point to test, not a rule. If something helps, breaks, or feels off, I'd like to hear about it. Open an issue here or reach me below.

## Credits

The idea of *doing and doubting* comes from Sherry Turkle, whose thinking on what we become when we talk to machines shaped this work.

## About

Made by Summer Arend, content designer and context engineer in Paris.

- Portfolio: [summerarend.com](https://summerarend.com)

## License

[CC BY 4.0](LICENSE.md). Use them, change them, share them; just credit the source.
