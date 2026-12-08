 Human-first skills

A little help for keeping humans at the helm while working with AI.

I built these after spending a lot of time building with agents, and
realizing how easy it is to get moving so fast that you stop questioning
the decisions along the way. The bots sound confident. The work keeps
growing. And somewhere in there, you can lose track of what you were
trying to do in the first place.

These skills are a way to pause, pull back, and stay close to the work.
They won't make the decisions for you. They help you see what's happening
so you can make them yourself.

And yes, I built more tools to help keep things human. The irony is not
lost on me.

I'm sharing these at *The System Is the Prompt* in Paris on December 9,
2026.


## The skills

| Skill | What it does |
|---|---|
| [Humans at the helm](skills/humans-at-the-helm/SKILL.md) | For when you're building, debugging, or working through decisions with an
agent and want to keep track of who's deciding what.

It asks what you want to achieve and how you want to work, flags confident
claims, and checks in before changes that are hard to undo. It also keeps a
decision log and helps you step back if you've gone three rounds on the same
problem without clear progress.

**Start here if:** You want help staying involved in the decisions while
the agent does more of the work. |

| [Grounding and clarity](skills/grounding-and-clarity/SKILL.md) | For when the work is getting bigger, more complicated, or further away from
what you asked for.

It helps establish the goal, scope, and what “done” looks like. As new
things come up, it sorts them into what needs attention now and what can
wait, and asks for plain-language explanations along the way.

**Start here if:** You need to get back to the point and work out what's
actually needed. |

| [Human-first skill audit](skills/human-first-skill-audit/SKILL.md) | For when you're writing skills of your own and want to know whether
another person can follow them.

It reviews skill files for things like jargon, unclear ownership,
repetition, and conflicting instructions. It also includes a small
readability script. The audit reports what it finds; it doesn't edit
your files or decide whether your method is right.

**Start here if:** You want another set of eyes on a skill you've written.

The first two skills can work on their own or together. Humans at the helm
focuses on your intent, decisions, and how you want to work. Grounding
and clarity focuses on scope, plain language, and knowing when to stop.  | 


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

These skills were inspired by Sherry Turkle's work on *doing and doubting*:
the idea that good work needs both making something and questioning it.


## About

Made by Summer Arend, content designer and context engineer in Paris.

- Portfolio: [summerarend.com](https://summerarend.com)

## License

[CC BY 4.0](LICENSE.md). Use them, change them, share them; just credit the source.
