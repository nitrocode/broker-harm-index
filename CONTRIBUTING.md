# Contributing

Edit one file: `_data/brokers.yaml`. JSON and CSV files are generated views. Do not edit them by hand.

## Add a broker

Add one object to the `brokers` list. Required fields:

- `name`, `website`, `category`
- `discovered_via`: where you found it. Name the list or page. Never guess.
- `coverage`: `not yet tested` for a new broker
- `opt_out`: method plus email, form, phone, mail, account booleans
- `opt_out.email_scope`: `unknown` unless you tested it
- `search_visible`: `yes`, `no`, or `unknown`
- `why_not_scored` and `next_step`

## Change a grade

A grade change needs evidence. State what you ran, when, and what happened. Update `evidence` and `last_verified`. Grade score must equal 100 minus harm index.

## Never add

- Personal data of any person
- Listing URLs for a person
- Ticket numbers, message IDs, or email addresses of consumers
- A guessed origin, route, or score

Keep text short. Use the word email, not letter, for electronic mail.
