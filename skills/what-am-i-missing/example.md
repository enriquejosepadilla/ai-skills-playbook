# Example: /what-am-i-missing

![Doodle of what what-am-i-missing does](doodle.png)

## When to reach for it
Right before writing a spec for a new script, app, or workflow, to avoid rebuilding a solved problem from scratch.

## Flow
```mermaid
flowchart LR
    A["Restate job generically"] --> B["Check existing tools and scripts"]
    B --> C["Privacy-screen search queries"]
    C --> D["Find 5-10 options; open top 2 official pages"]
    D --> E{"Saves real work?"}
    E -->|No| F["Stop: Nothing to add. Go build it."]
    E -->|Yes| G["Return Use, Buy, Borrow, or Build + table"]
```

## Input
> "I want to build an app for our community garden's tool shed, so we know who borrowed what. Today we use a shared spreadsheet."

## Output

**Borrow.** You already have a shared spreadsheet. [Snipe-IT](https://github.com/grokability/snipe-it) (15.4k stars) is free if you host it yourself. It shows who has each item, keeps its history and prints labels. It needs a web server; what that would cost you is `not confirmed`. Left to do: set it up, add your tools and label them.

| Option | Stars/Rating | Role | Status |
| --- | --- | --- | --- |
| [Snipe-IT](https://github.com/grokability/snipe-it) | 15.4k stars | Open-source asset checkout and history | opened |
| [Homebox](https://github.com/sysadminsmedia/homebox) | 8.2k stars | Self-hosted home inventory | opened |
| [Lend Engine](https://www.lend-engine.com) | not confirmed | Hosted lending-library software | seen in search |
| [myTurn](https://myturn.com) | not confirmed | Hosted lending-library software | seen in search |
| [InvenTree](https://github.com/inventree/InvenTree) | 8.3k stars | Open-source inventory system | seen in search |

## It's working if
You cut half of your planned weekend builds down to a 10-minute reuse or borrow decision, and never waste a day reinventing a feature you already pay for.
