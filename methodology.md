# Methodology

Grade score runs 0 to 100. Higher is better. Grade score = 100 minus harm index.

Grades: A 90-100, B 80-89, C 70-79, D 60-69, F below 60. All 40 scored brokers grade F. Average grade score is 33.5.

| Harm part | Weight | What it means |
|---|---:|---|
| Opt-out difficulty | 30% | How hard exit is |
| Data breadth | 20% | How much data shows |
| Responsiveness | 15% | Silence scores high |
| Persistence | 15% | Re-listing scores 10 |
| Transparency | 10% | Dark patterns score high |
| Reach | 10% | Public search scores 10 |

Each part runs 0 to 10 harm. We weight each part. We scale the sum to 100 harm. Then we subtract from 100.

## Key rules

- No route at all scores difficulty 10.
- ID, card, or paid trial scores difficulty 9.
- Email opt-out scores difficulty 5.
- No record scores difficulty 0.
- Verified removal scores persistence 0.
- Unknown persistence scores 5.
- Re-listing scores persistence 10.

No evidence means no score for that part. We rescale the other parts. Untested never means no route.

## Why only 40 scored?

A grade needs a real opt-out run. Forty brokers have that evidence. They came from a priority list. The other 1,041 wait for pilot tests. Many are non-US, B2B, or duplicates. Some lack any route on file.

Each unscored row states why, plus the next step. That reason is derived from registry fields. It is not verified per broker.

## Fields

- **Discovered via:** where we found the broker. Lists include Optery, cvs0, BADBOOL, PersProtect, and Bazzell. Unknown origins say so. We never invent an origin.
- **Website:** the broker site. It is not the discovery source.
- **Opt-out method:** email, form, phone, mail, or account. Each has its own column.
- **Email scope:** one email for many people, or unique email per opt-out. Mostly unknown. BeenVerified needs a unique email. Plus aliases were rejected. A dot variant was accepted.
- **Search visible:** yes, no, or unknown. Yes means a listing shows in web search. No account is needed. Unknown means untested.

## Evidence

Scores come from real opt-out runs. Runs used email, forms, and suppression tools. Each card shows evidence and last verified date.

Never add personal data. Never add a listing URL. Never add ticket numbers.

## Limits

40 of 1,081 registry brokers are scored. Unscored does not mean safe. Persistence is untested for many brokers. Grades will change after re-checks.
