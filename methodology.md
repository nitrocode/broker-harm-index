# Methodology

## The index

The Broker Harm Index runs from 0 to 100. A higher number means a worse broker. We score six dimensions. Each dimension runs from 0 to 10. We weight the dimensions. We add the weighted scores. We scale the sum to 0 to 100. We round the index to the nearest whole number.

## Dimensions and weights

- Opt-out difficulty: 30 percent.
- Data breadth and sensitivity: 20 percent.
- Responsiveness: 15 percent.
- Persistence and re-listing: 15 percent.
- Transparency and dark patterns: 10 percent.
- Reach: 10 percent.

## Opt-out difficulty

- 10: verified no route. No opt-out path exists. We verified this in a real run.
- 9: demands an ID photo, a card number, or a paid trial.
- 8: a CAPTCHA blocks humans. The check fails even for a real person.
- 6: a form plus a 45-day wait.
- 5: an email letter.
- 2: a one-click form.
- 0: no record or no listing. Nothing exists to remove.

## The no-route rule

A verified no-opt-out route is the most harmful case. It scores 10 on opt-out difficulty. A broker with any working route scores below 10, even when the route is bad. A demand for an ID photo scores 9, not 10. A CAPTCHA that blocks humans scores 8, not 10. Only a verified absence of any route scores 10.

"Not yet tested" is unknown, not 10. Never score an untested broker as no-route. An untested broker gets no difficulty score at all. It stays out of the ranked table until a real run tests it. Five brokers carry the "no way out" mark. Each one has a verified no-opt-out route. See the ranking for the list.

## Data breadth and sensitivity

- Low (0 to 3): name and address only, or a narrow record type with no listing found.
- Medium (4 to 6): name, address, and age, or a business or genealogy record.
- High (7 to 10): name, address, phone, birth date, relatives, or criminal or financial records.

## Responsiveness

- Low (0 to 3): the broker confirms removal or sends a clear receipt.
- Medium (4 to 6): the broker replies, but the outcome is mixed or still waiting.
- High (7 to 10): the broker stays silent, loops an auto-reply, or bounces the message.

## Persistence and re-listing

- 0: a post-removal check confirms the listing is gone.
- 5: unknown. The removal is recent, and no re-check has run yet.
- 10: the record came back after removal.

## Transparency and dark patterns

- Low (0 to 3): the opt-out path is clear and honest.
- Medium (4 to 6): the path works, but it hides steps or demands extra data.
- High (7 to 10): the path deceives. Examples include a toggle that removes nothing, a form that demands data that cannot exist, and a dead removal link.

## Reach

- 10: open to anyone. Any person can search and view the profile.
- 7: consumer-facing, but not a free people-search directory.
- 4: business to business only. The broker sells to companies, not to the public.

## Unknown dimensions

A dimension with no evidence stays blank. We exclude it from that broker's average. We rescale the weights over the scored dimensions only. A broker scored on fewer dimensions carries more uncertainty. The data file states how many dimensions each broker scored on. Three brokers scored on only three dimensions. Each one has a verified no-opt-out route.

## Evidence rules

Score only brokers with real evidence. Use letters, web forms, and suppression tools from real runs. Record the route, the steps, and the outcome. Never invent a score. Never score a broker from a guess. Never add personal data. See the no-PII rule in the README.

## Not scored

These brokers have evidence that is too thin or duplicative to score. They stay out of the ranked table.

- TruthFinder: the evidence overlaps Intelius and PeopleConnect. Its email does not exist.
- EasyBackgroundChecks: an Intelius brand. It shares the same suppression-tool route.
- Veripages: no record found. The removal flow hit a Turnstile check that would not clear.
- National Public Data: no record found. The opt-out page needs a profile URL that does not exist.
- SpyFly: the evidence matches Acxiom and Private Records. A letter went out. No reply arrived.

Men Stopping Violence is not a broker. It is excluded. A record for a different person with the same name was found there by mistake.

## Coverage and limits

40 of 1,080 brokers in our registry scored so far. Unscored does not mean safe. The registry itself is incomplete. 39 of the 40 scored brokers appear in the registry. FamilyTreeNow is not in the registry at all. The real world holds thousands more brokers than our registry lists. Persistence is untested for 25 of 40 brokers. Most removals are recent. Re-checks will change some scores.
