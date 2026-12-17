# Contributing

One award per record. The record is only useful if a reader can follow every claim back to the funder's own page.

## The rule

A reason is what the funder said about why this recipient was chosen. If the funder did not say it, the record says `none_published`.

Never write a reason from inference. "They fund AI safety so this was probably an AI safety bet" is not a reason. Neither is a programme description reused as if it were about one award.

## Checklist for a new record

1. Open the funder's own award page. Not a press summary, not an aggregator.
2. Copy the recipient name exactly as published, plus type and location.
3. Copy the amount and currency exactly. If the page shows no amount, set `amount: null` and explain in `amount_note` what is missing and where you looked.
4. Copy `purpose` in your own words: what the money is for.
5. Copy the reason as a verbatim quote, and set `reason.type`:
   - `selection_citation`: a short statement of why this recipient was chosen (MacArthur Fellows).
   - `funder_rationale`: a longer writeup of the decision (Coefficient Giving grant pages).
   - `purpose_statement`: the funder says what the money is for, not why this recipient (Gates Purpose field).
   - `project_abstract`: the recipient's own summary, published by the funder (Wellcome, NSF, NIH).
   - `none_published`: the funder publishes the award but no reason.
6. Set `is_funder_words` true only for the first three.
7. Put the URL you copied from in `reason.source_url`, and list every page you used in `sources`.
7a. Fill `route`. If someone can apply or be nominated, say who and how, and give the deadline. If they cannot, say so in `notes`. A prize with no application route is worth keeping, but it must not look like an opportunity.
8. Set `last_verified` to the date you read the pages.
9. Run `python3 scripts/validate.py`.

## What makes a good addition

A funder whose award records are public and rich: a page per award, with the recipient named, an amount, and something the funder wrote about it. Government award databases, foundation grant databases and open registries of grantmaking are the places this exists.

A funder that publishes only names is still worth a record if it is the honest state of a whole country or sector, as the BIRAC record is. Mark it `none_published` and say what is missing in `notes`.

## What not to add

- Awards you cannot open a source page for.
- Reasons assembled from a funder's strategy page, a news article, or an interview about a different grant.
- Amounts converted between currencies without saying so.

## Funders that publish a database rather than pages

Some funders publish one searchable database instead of a page per grant: Sloan, Hewlett, Packard, Candid. There is no stable per-grant URL to cite.

Add the record anyway, set `reason.source_url` to the database page, and say in `notes` that the database has no per-grant link and what the entry gave (grantee, amount, term, one-line description). Do not invent a detail page URL from a pattern.
