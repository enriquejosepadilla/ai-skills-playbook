# Example: /verify

![Doodle of what verify does](doodle.png)

## When to reach for it
Right before marking AI-produced work done, closing a task, or sharing a result whose counts or claims have not been checked by a fresh session.

## Flow
```mermaid
flowchart LR
    A["Contract and work pointers"] --> B{"Isolated session available?"}
    B -->|No| C["Stop: CAN'T VERIFY"]
    B -->|Yes| D["Fresh verifier opens primary evidence"]
    D --> E["Grade every criterion and factual claim"]
    E --> F{"Any FAIL or CAN'T VERIFY?"}
    F -->|Yes| G["Return FAIL or CAN'T VERIFY; keep open"]
    F -->|No| H["Return PASS with Proof line"]
```

## Input

**Contract (verbatim):**
- [ ] `menu/fall.md` lists all 6 gluten-free pastries.
- [ ] Every item in `menu/fall.md` includes an allergen tag in parentheses.
- [ ] Total item count in `menu/fall.md` is 14.

**Work pointer:** `menu/fall.md` plus agent summary:
> "Updated the Maple Street Bakery fall menu to 14 pastries, including 6 gluten-free options. Every item now carries an allergen tag, and this is our best autumn lineup yet."

## Output

*(The fresh verifier opened `menu/fall.md` directly and counted lines, `GF` tags, and allergen parentheses without reading the builder's chat.)*

| # | Criterion, then claim (quoted) | Mark | Evidence |
| --- | --- | --- | --- |
| 1 | `menu/fall.md` lists all 6 gluten-free pastries. | FAIL | Counted 5 `GF` entries in `menu/fall.md` (almond pear tart, buckwheat brownie, coconut macaroon, flourless chocolate torte, polenta lemon cake). |
| 2 | Every item in `menu/fall.md` includes an allergen tag in parentheses. | FAIL | `menu/fall.md` line 12 (Cinnamon brioche roll) has no allergen tag; 13 of 14 tagged. |
| 3 | Total item count in `menu/fall.md` is 14. | PASS | Counted 14 menu entries in `menu/fall.md`. |
| 4 | Claim: "Updated the Maple Street Bakery fall menu to 14 pastries" | PASS | Verified 14 entries in `menu/fall.md`. |
| 5 | Claim: "including 6 gluten-free options" | FAIL | Only 5 entries carry the `GF` marker in `menu/fall.md`. |
| 6 | Claim: "Every item now carries an allergen tag" | FAIL | `Cinnamon brioche roll` has no allergen tag. |

Not graded: "this is our best autumn lineup yet" (opinion)

VERDICT: FAIL

## It's working if
Silent omissions, miscounts, and unsupported claims get caught before anything closes or ships, and every closed task carries a verified proof line.
