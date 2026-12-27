# Example: /writing-style-profile

![Doodle of what writing-style-profile does](doodle.png)

## When to reach for it
When you want an AI to draft emails, chats, or posts that match how you actually write—and to keep learning whenever you edit its drafts.

## Flow
```mermaid
flowchart LR
    A["Check 5+ samples (stop if fewer)"] --> B["Strip private details"]
    B --> C["Measure habits by format and audience"]
    C --> D["Get yes to save profile"]
    D --> E["Draft for format and audience"]
    E --> F["Propose edit updates and get yes"]
```

## Input
> Build my writing-style profile from these 5 real pieces I wrote for Mossboot Hiking Club:
>
> 1. **Email (to a new hiker):**
>    Subject: Saturday hike plan
>    Hi Tessa,
>    We meet at Fernbend Lot at seven sharp. Bring two liters of water and sturdy boots. Reply here if you need a ride.
>    Best,
>    Milo
>
> 2. **Email (to a trail lead):**
>    Subject: Mud on Thistlehook Spur
>    Hi Bram,
>    Heavy rain washed out the east turn last night. Can you mark the upper path before Friday? Send a short note once it is ready.
>    Thanks,
>    Milo
>
> 3. **Chat (to trail leads):**
>    packed extra lamps for fernbend lot, grabbing the first aid kit now
>
> 4. **Chat (to all members):**
>    heads up everyone, the main gate opens early tomorrow, hot tea in the trunk
>
> 5. **Long writing (trip recap for all members):**
>    ## Rain on Lichenfall Loop
>    Twelve hikers started up Lichenfall Loop at dawn in light rain. Fog hid the ridge until we reached the stone bench.
>
>    ## What Worked
>    - Tall boots kept dry socks through every creek crossing.
>    - Pausing at each fork kept the whole group together.
>    - Warm tea at the turnaround revived cold hands fast.
>
>    We finished forty minutes late, and nobody rushed the walk back down.
>
> After saving the profile, draft an email to a new hiker with these facts: Sunday walk meets at Fernbend Lot at eight; bring a rain jacket and trail snacks; reply if they would like a ride.
>
> Then update the profile from my edit: I changed `Hi [Name],` to `Hey [Name],` and changed `if you would like a ride.` to `if you'd like a ride.`

## Output
```markdown
### 1. Proposed Profile (say "yes" to save)

# Writing Style Profile
- **Samples measured:** 5 (2 emails, 2 chats, 1 long writing)

## Email
- **Subject lines:** 3 to 4 words, no ending period.
- **Openings:** `Hi [Name],` (2 of 2).
- **Body layout:** 1 paragraph of 3 sentences (6 body sentences total).
- **Body sentence length:** 7 to 9 words (average 8 words).
- **Punctuation:** 0 exclamation marks, 0 em dashes, 0 contractions.
- **Audience differences:**
  - *To new hikers:* states details in sentences 1 and 2, ends with a reply prompt in sentence 3, signs off `Best,`.
  - *To leads:* states an issue in sentence 1, asks a question in sentence 2, requests a reply in sentence 3, signs off `Thanks,`.
  - *Other audiences:* not yet sampled.

## Chat
- **Message length:** 1 line of 12 to 14 words (average 13 words across 2 messages).
- **Capitalization and punctuation:** all lowercase, no ending period, clauses joined by commas, 0 exclamation marks, 0 contractions.
- **Sign-offs:** none.
- **Audience differences:**
  - *To leads:* no opener; starts with the action.
  - *To all members:* starts with a group callout (`heads up everyone,`).

## Long Writing
- **Structure:** 2 `##` headings, 2 prose paragraphs (2 sentences before the list, 1 sentence after), and 1 bullet list of 3 items.
- **Sentence length:** prose sentences are 10 to 12 words (average 11 words); bullet items are 9 words each (average 10 words across all 6 sentences).
- **Capitalization and punctuation:** standard capitalization and periods, 0 exclamation marks, 0 em dashes, 0 contractions.
- **Audience differences:**
  - *To all members:* places a 2-sentence paragraph under the first `##` heading, a 3-item bullet list under the second `##` heading, and a 1-sentence closing paragraph.
  - *Other audiences:* not yet sampled.

---

### 2. Draft (after profile approval; not sent)

Subject: Sunday walk plan
Hi [Name],
We meet at Fernbend Lot at eight on Sunday. Bring a rain jacket and trail snacks. Reply here if you would like a ride.
Best,
[Your name]

*(Draft only—nothing has been sent. Say **yes** if you want to send it as written.)*

---

### 3. Proposed Profile Update (from your edit; say "yes" to apply)

Observed changes in your edited email to a new hiker:
1. Greeting changed from `Hi [Name],` to `Hey [Name],`.
2. Replaced `you would` with the contraction `you'd`.

Proposed edits to **Email**:
- Under **Openings / To new hikers:** change greeting to `Hey [Name],` (keep `Hi [Name],` for leads).
- Under **Punctuation:** change `0 contractions` to `contractions allowed in emails to new hikers; 0 contractions observed with leads`.

*(Not saved yet. Say **yes** to update your profile with these changes.)*
```

## It's working if
Your profile contains only countable habits with zero private details, drafts match the format and reader without sounding generic, and every edit tightens the profile only after you say yes.
