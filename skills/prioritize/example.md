# Example: /prioritize

![Doodle of what prioritize does](doodle.png)

## When to reach for it
At the start of a busy day or week when several good projects compete for your attention and you need an honest rank order before time-blocking.

## Flow
```mermaid
flowchart LR
    A["Check day off and energy"] --> B{"Normal capacity?"}
    B -->|Low or off| C["Stop: suggest rest or 1 light pick"]
    B -->|Yes| D["Trace candidates to intrinsic why"]
    D --> E["Rank top 4 + stress-test close call"]
    E --> F["List up to 3 unblocked tasks per pick"]
    F --> G["Return table + dependency diagram + waterline prompt"]
```

## Input
> "What should I work on today for our neighborhood bakery? It's a work day and my energy is high. What matters most: keeping the bakery open, so the neighborhood has fresh bread.
> 1. **Online pre-order form.** It's broken, so regulars can't order for the weekend. To do: find the checkout error.
> 2. **Wholesale quote.** I promised it to two cafes by tonight, and their orders would cover the rent. To do: check the flour cost per loaf.
> 3. **New pastry box sticker.** To do: pick two fonts."

## Output

| Rank | Project | Why it matters | Next actions |
| --- | --- | --- | --- |
| 1 | Wholesale quote | Promised for tonight -> cafe orders cover the rent -> the bakery stays open | Check the flour cost per loaf |
| 2 | Online pre-order form | Regulars can order for the weekend -> the neighborhood has fresh bread | Find the checkout error |
| 3 | New pastry box sticker | `why unclear` | Pick two fonts |

**Closest call ([cost of delay](https://en.wikipedia.org/wiki/Cost_of_delay)):** the form has a real case for first, because regulars can't order until it works. The quote still wins: it's promised for tonight, and the rent keeps the bakery open.

```mermaid
flowchart LR
    P1["Wholesale quote"] --> G1["Cafe orders that cover the rent"]
    P2["Pre-order form"] --> G2["Weekend orders from regulars"]
    P3["Box sticker"] --> G3["Why unclear"]
```

What is the new sticker for? If it helps keep the bakery open, it could move up.

Which of these are you picking, and where is your waterline?

## It's working if
Urgent-looking busywork drops below the waterline, and you start every day knowing both what matters most and what is explicitly okay to skip.
