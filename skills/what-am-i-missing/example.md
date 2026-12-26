# Example: /what-am-i-missing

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
> "I want to build a tool-shed checkout tracker app for our 30-member community garden so we know who borrowed the wheelbarrow or hedge trimmer."

## Output

**Borrow** — You already have a shared spreadsheet, which lacks QR checkouts and return tracking. [Snipe-IT](https://github.com/grokability/snipe-it) (15.4k GitHub stars) already handles asset labels, borrower history, and due dates out of the box; small-club hosting cost is `not confirmed` until you pick a host. Left to do: deploy one instance and print QR stickers for the 15 shared tools.

| Option | Stars / Rating | Role | Status |
| --- | --- | --- | --- |
| [Snipe-IT](https://github.com/grokability/snipe-it) | 15.4k stars | Open-source asset checkout and return tracker | opened |
| [Homebox](https://github.com/sysadminsmedia/homebox) | 8.2k stars | Lightweight self-hosted inventory organizer | opened |
| [InvenTree](https://github.com/inventree/InvenTree) | 8.3k stars | Open-source parts and equipment inventory system | seen in search |
| [Lend Engine](https://www.lend-engine.com) | Commercial | Library-of-things membership and loan platform | seen in search |
| [MyTurn](https://myturn.com) | Commercial | Community tool-lending inventory system | seen in search |

## It's working if
You cut half of your planned weekend builds down to a 10-minute reuse or borrow decision, and never waste a day reinventing a feature you already pay for.
