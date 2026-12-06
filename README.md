# Broker Harm Index

We rank data brokers by how harmful they are. The scores come from real opt-out runs in December 2026. A higher index means a worse broker. The index runs from 0 to 100.

## What is here

- `index.md` is the site. It holds the scored ranking and the full broker list.
- `data/brokers.csv` holds the 40 scored brokers. It holds every dimension score and the final index.
- `data/brokers-all.csv` holds all 1,080 brokers in our registry. It marks each one as scored or not yet tested.
- `methodology.md` holds the full rubric. It states how each score is set.
- `testimony-one-pager.md` holds a one-page exhibit. It serves testimony for Nebraska LB 602.

## Coverage

40 of 1,080 brokers in our registry scored so far. Unscored does not mean safe. The registry itself is incomplete. The real world holds thousands more brokers than our registry lists.

## How to read the index

Read the index as a harm score. 100 is the worst. 0 is the best. The average scored broker sits at 65.5. A broker with a verified no-opt-out route scores 10 on opt-out difficulty. An untested broker never scores 10. A dash means we have no evidence for that dimension. The index averages only the scored dimensions.

## How to contribute

Add a broker only with evidence from a real opt-out run. Follow `methodology.md`. State the route, the steps, and the outcome. Never add personal data. See the no-PII rule below.

## No-PII rule

Never add a listing URL that identifies a person. Never add a name, a birth date, or a street address. Never add a ticket number or a message ID. Broker names and broker public contacts are fine. Broker behavior is fine.

## Evidence source

The evidence comes from real opt-out runs in December 2026. The runs covered a family of 12 people. The work used letters, web forms, and suppression tools. The per-broker process notes live in a separate playbook. This repo holds only the scored results.

## License

MIT. See `LICENSE`.
