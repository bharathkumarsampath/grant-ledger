# Grant Ledger

Open funding programmes, each with the people and organisations that actually won, how much they got, and what the funder said it saw in them.

Most grant directories tell you where to apply. Almost none tell you who won last time, and fewer still tell you why the funder picked them. That second half is the part an applicant can learn from: the funder's own sentence about a past recipient is the closest thing to a statement of what it rewards.

This repo is a data model, a rule, and a corpus of records taken all the way through: funder, programme, award, recipient, amount, the funder's words with a link to where they were published, and whether a person can act on the programme.

```
data/grants.json        109 records across 25 funders
schema/grant.schema.json
scripts/validate.py     python3 scripts/validate.py
CONTRIBUTING.md         the rule, in checklist form
```

## The rule

Every record separates three things that are usually blurred together:

1. **Purpose**: what the money is for.
2. **Reason**: why this recipient was chosen, in the funder's words.
3. **Source**: the URL where the funder published those words.

If a funder publishes only the recipient and the amount, the record says `none_published`. It does not fill the gap with inference. A reason typed `selection_citation`, `funder_rationale` or `purpose_statement` must be flagged `is_funder_words: true`; a project summary written by the applicant is typed `project_abstract` and flagged `false`. `scripts/validate.py` enforces this.

## The three questions

### 1. Does a global version of indiagrants.org exist?

Not as an open-source, open-data, global directory at that depth. India Grants is India-only: its `data.zip` holds `institutions.csv` (453 institutions) and `grants.csv` (7,167 opportunities) with amounts, currencies, deadlines, eligibility and field classifications. It is open calls only; it carries no recipients.

What exists globally is thinner or narrower:

- **Opengrantindex** (`SIP-01/Opengrantindex`, MIT) is the honest closest match: an open-source, community-maintained index of grants, fellowships, bounties, RFPs, accelerators and prizes, built to join live calls to historical awards. It is real but nascent, with a handful of contributors.
- **research-atlas** builds a global research funding graph from CORDIS, NSF, NIH and UKRI, but it is academic research only and carries no selection reasons.
- Deep open datasets exist, but each is one geography: **GrantNav** is UK, **CORDIS** is EU, **Grants.gov** and **USAspending** are US federal.
- Global directories exist as products, not open data: **EasyGrant** (638 funders), **CapEasy** (3,734 programmes), **GrantsForGlobal**, **The Grant Desk**.

So the global version of India Grants is a commercial directory, not a public dataset.

### 2. Is there a funding version for companies and founders rather than academic researchers?

Yes, and it is crowded, but almost all of it is programmes-only and closed.

| Directory | Scope | Access |
| --- | --- | --- |
| CapEasy | 3,734 startup funding programmes, 39 countries | free names and amounts, $2/month for detail |
| Find Startup Funding | 5,835 programmes, 1,216 open | free/paid |
| Where to Apply | 723 grants, accelerators and fellowships for founders | free |
| EasyGrant | opportunities from 638 funders worldwide | free/paid |
| Firstcheque | 128 funders in 25 countries taking applications from early-stage, solo or bootstrapped founders | free table |
| The Grant Index, StayClued, businesschain.us, KenjiAI | country and stage slices of the same idea | mixed |

Open-source equivalents are lists rather than data: **awesome-grants**, **Opengrantindex**, **OSS.Fund** (open-source funding only), **Firstcheque**.

None of these carries past recipients. For founder-facing programmes, recipient data is published by the funders themselves and in forms that are hard to aggregate: BIRAC's Biotechnology Ignition Grant publishes awardee PDFs per round with names and proposal reference numbers, no amounts; SBIR/STTR awards sit in USAspending; Innovate UK awards sit in Gateway to Research.

### 3. Does any repo already carry programmes plus past recipients plus the reasons?

Not all three joined together, and no repo carries the reasons as a field. Two of the three exist at scale, and the third exists only inside individual funders.

**Programmes, recipients, amounts and a purpose field, at scale:**

| Source | Size | What is missing |
| --- | --- | --- |
| 360Giving GrantNav | 1,466,625 grants, £335.6bn, 341 UK funders, 443,853 recipient organisations and 182,988 individuals, 1991 to 2026 | the reason; it has a description of the grant |
| funders.opengrants.io | 15,301,816 grant rows, 196,588 US funders, 905,921 resolved recipients, `grant_purpose` column, Apache 2.0 | the reason |
| DataDawn 990data_public | 14,823,095 grant rows from IRS e-file | the reason |
| Open Grant Data (`qwntl-labs`, Hugging Face) | 756,453 funders, 95,735 opportunities, 7,525,377 funder-to-recipient edges, 1,810,300 recipients, CC0, June 2026 snapshot, unmaintained | the reason |
| WHOFUNDS grant graph | every Form 990-PF grant with the recipient's EIN resolved, CC0 | the reason |
| Candid grants dataset | funders, recipients, purpose | the reason, and it is a paid product |
| EA Grants Database, oss-funding | 6 EA grantmakers; open-source grants | the reason |

**The reason exists only funder by funder:**

- **Coefficient Giving** (formerly Open Philanthropy) publishes each grant with a writeup that says, in its own words, why it made the grant, and offers a full archive CSV whose `Details` column carries that text.
- **MacArthur** publishes a citation for every Fellow, and a CSV of all Fellows.
- **Gates** publishes a `Purpose` field per grant.
- **Wellcome**, **NSF** and **NIH** publish the funded project's own summary, not a selection rationale.

The nearest thing to all three in one place is Coefficient Giving's own archive: one funder, reasons included, no open calls. No aggregator joins reasons to programmes and recipients, which is the gap this repo is built around.

### Where the reason actually lives

The pattern across fifteen funders: a written reason comes from bodies that must justify a decision in public, and almost nowhere else.

- **Prize citations.** A prize exists to say what was recognised. Nobel, Pritzker, Turing, Infosys, Right Livelihood, the Fields Medal, the Abel Prize, the Holberg Prize, the Pulitzer Prizes, the Kyoto Prize, the Balzan Prize, the Wolf Prize and the Shaw Prize each publish a citation per laureate, written by the committee, naming what the work was for. That sentence is the reason. The Pulitzer even publishes citations for finalists who did not win.
- **Fellowship citations.** MacArthur writes a citation per Fellow, in the same shape as a prize citation.
- **Grant writeups.** Coefficient Giving's older grant pages explain the decision in a paragraph, including what the funder was uncertain about.
- **Everything else.** Foundations with grants databases publish a purpose line or the grantee's own abstract. Those records are in the repo and typed honestly, but they are not the scarce thing.

## Routes, not just reasons

A citation with no way in is a museum piece. Every record carries a `route`, and the counts are the honest measure of how much of this repo a person can act on:

| Route | Records | What it means |
| --- | --- | --- |
| open_call | 20 | anyone eligible may apply |
| open_nomination | 1 | anyone may nominate |
| entry | 1 | a submission route with published rules |
| nomination | 60 | laureates are nominated by invited people |
| invitation_only | 22 | grants are made by invitation |

## What the winners have in common

One line per funder, drawn only from the records in this repo and only where the pattern is visible across them. Funders with a single record are left out, because one award is not a pattern.

| Funder | Records | The pattern across its published reasons |
| --- | --- | --- |
| John D. and Catherine T. MacArthur Foundation | 47 | Every citation is a single phrase opening with a gerund that says what the person's work does to a field or a community. None names a degree, a post, an institution or a prior prize, and none is longer than one sentence. |
| Coefficient Giving (formerly Open Philanthropy) | 9 | Each writeup justifies the decision by fit with a named focus area, by prior support, or by the funder's view that an area is neglected. Several say the amount was set by a committee's judgment rather than by the proposal alone. |
| Columbia University (Pulitzer Prizes) | 4 | Each citation names the reporting and its effect in one sentence, and the board publishes citations for the finalists who lost as well as the winners. |
| Right Livelihood Foundation | 3 | Each citation is a single sentence beginning For that names a change in power or practice, not a body of research or a career. |
| US National Science Foundation | 6 | Every abstract opens with a problem and then describes the method. None explains why this proposal was selected over the others reviewed. |
| Bill & Melinda Gates Foundation | 4 | All four read as a deliverable beginning To: to build, to create, to evaluate. None is a judgment about the grantee. |
| John S. and James L. Knight Foundation | 5 | Each describes the local project's effect rather than the organisation's record or capacity. |
| William and Flora Hewlett Foundation | 4 | Each pairs a short purpose line with a description of the grantee organisation. None explains why this grantee was chosen. |
| Alfred P. Sloan Foundation | 3 | All three describe a pathway outcome for students, such as entering graduate study, rather than the research itself. |
| Wellcome Trust | 3 | Each is the grantholder's own summary and opens with a gap in knowledge or a burden of disease, not with the team's track record. |
| European Commission (Horizon Europe) | 2 | Both objectives are written by the consortium, describe the problem and the work, and report no evaluation of the proposal. |
| Infosys Science Foundation | 2 | Both citations name the specific result and are written in the foundation's voice: the prize is awarded to the laureate for a named contribution. |
| International Mathematical Union | 2 | Both citations name the specific theorems or conjectures solved rather than the field or the person's standing. |
| European Innovation Council (EIC Accelerator) | 2 | Each recipient gets a one-line description of the technology. No company's case is explained. |
| Echoing Green | 2 | Both entries are the organisation's own overview. The selection panel's reasoning is not published. |
| Biotechnology Industry Research Assistance Council (BIRAC), Government of India | 2 | Both rounds publish applicant names and selection scores. Neither publishes a reason or an amount. |

The file behind this table is `data/funders.json`, with the basis for each line (how many citations it rests on).

## The landscape

`Reason` below means a published statement of why this recipient was chosen, not a description of the grant.

| Source | Covers | Open calls | Past awards | Names recipients | Amounts | Reason | Access | Link |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| India Grants | India; research grants, fellowships, travel; 453 institutions, 7,167 opportunities | yes | no | no | ranges | no | open data zip, CC BY-SA 4.0 | https://indiagrants.org |
| 360Giving GrantNav | UK funders on the 360Giving standard; 1.47M grants, 341 funders | no | yes | yes | yes | no | open, CC BY 4.0 | https://grantnav.threesixtygiving.org |
| funders.opengrants.io | US foundation grants from filings; 15.3M rows | no | yes | yes | yes | no | open, Apache 2.0 | https://funders.opengrants.io/data |
| DataDawn 990data_public | IRS e-file grants; 14.8M rows | no | yes | yes | yes | no | public records | https://data.datadawn.org/990data_public/grants |
| Open Grant Data (qwntl-labs) | 756k US funders, 95.7k opportunities, 7.5M edges, 1.8M recipients | yes | yes | yes | yes | no | CC0, one snapshot | https://huggingface.co/datasets/qwntl-labs/open-grant-data |
| WHOFUNDS grant graph | every 990-PF grant, recipient EIN resolved | no | yes | yes | yes | no | CC0 | https://github.com/theguysaccount/whofunds-open-grant-graph |
| Candid grants dataset | global funders, recipients, purpose | no | yes | yes | yes | no | paid | https://data.candid.org/reference/grants-datasets |
| Grants.gov | US federal funding opportunities | yes | no | no | ceilings | no | open | https://www.grants.gov |
| USAspending | US federal awards including grants | no | yes | yes | yes | no | open | https://www.usaspending.gov |
| NIH RePORTER | NIH awards, PIs, organisations, abstracts | no | yes | yes | yes | no | open API | https://reporter.nih.gov |
| NSF Award Search | NSF awards, abstracts, bulk JSON by year | yes | yes | yes | yes | no | open | https://www.nsf.gov/awardsearch/ |
| CORDIS | EU framework projects, participants, EU contribution, objectives | no | yes | yes | yes | no | open data | https://cordis.europa.eu/projects |
| UKRI Gateway to Research | UKRI projects, people, organisations, outcomes | no | yes | yes | yes | no | open | https://gtr.ukri.org |
| Wellcome funding portfolio | funded people and projects | no | yes | yes | sometimes | no | free | https://wellcome.org/research-funding/funding-portfolio |
| Gates Committed Grants | grants since 1994 | no | yes | yes | yes | purpose only | free, spreadsheet | https://www.gatesfoundation.org/about/committed-grants |
| MacArthur Fellows | every Fellow with a citation; CSV of all Fellows | no | yes | yes | yes | yes, per Fellow | free, CSV | https://www.macfound.org/programs/awards/fellows/results |
| Coefficient Giving grants | grants with writeups; archive CSV with a Details column | no | yes | yes | yes | yes | free, CSV | https://www.openphilanthropy.org/grants/ |
| rufuspollock/open-philanthropy-grants | archived Open Phil grants database | no | yes | yes | yes | as published by source | CC0 | https://github.com/rufuspollock/open-philanthropy-grants |
| datasets/giving-data | multi-funder giving data (Open Phil, Yield Giving) | no | yes | yes | yes | no | CC0 | https://github.com/datasets/giving-data |
| EA Grants Database | 6 effective-altruism grantmakers | no | yes | yes | yes | no | open | https://github.com/Brian-Foerster/EAGrantsDatabase |
| oss-funding | grants to open-source projects | no | yes | yes | yes | no | Apache 2.0 | https://github.com/opensource-observer/oss-funding |
| research-atlas | global research funding graph, CORDIS/NSF/NIH/UKRI connectors | no | yes | yes | yes | no | MIT | https://github.com/bucket-foundation/research-atlas |
| Opengrantindex | open-source global index of grants, bounties, RFPs, accelerators; joins calls to award history | yes | planned | no | sometimes | no | MIT | https://github.com/SIP-01/Opengrantindex |
| awesome-grants | curated worldwide funding list | yes | no | no | sometimes | no | open | https://github.com/yueyuel/awesome-grants |
| CapEasy | 3,734 startup funding programmes, 39 countries | yes | no | no | yes | no | $2/month for detail | https://capeasy.co |
| Find Startup Funding | 5,835 programmes, 1,216 open | yes | no | no | yes | no | free/paid | https://findstartupfunding.com |
| Where to Apply | 723 grants, accelerators, fellowships for founders | yes | no | no | yes | no | free | https://www.wheretoapply.site |
| EasyGrant | opportunities from 638 funders | yes | no | no | sometimes | no | free/paid | https://app.easygrant.io/discover |
| Firstcheque | 128 funders in 25 countries for early-stage founders | yes | no | no | cheque size | no | free table | https://firstcheque.org/funders |
| Grantmakers.io | US foundation 990 giving history | no | yes | yes | yes | no | free | https://www.grantmakers.io |
| BIRAC Biotechnology Ignition Grant | Indian biotech ignition grants, awardee PDFs per round | yes | yes | yes | no | no | free PDFs | https://birac.nic.in/big.php |
| OSS.Fund | directory of open-source funding platforms | n/a | no | no | no | no | free | https://www.oss.fund/directory/ |

## The data model

One JSON object per award, in `data/grants.json`. The fields that carry the idea:

- `recipients[]`: name, type (individual, company, university, nonprofit, government, consortium), location. More than one when an award has co-grantees.
- `award`: amount, currency, year, date, duration, and an `amount_note` that must say what is missing when the amount is null.
- `purpose`: what the money is for.
- `reason.type`: one of `selection_citation`, `funder_rationale`, `purpose_statement`, `project_abstract`, `none_published`.
- `reason.is_funder_words`: true only when the quoted words are the funder's own about the award.
- `reason.source_url`: where those words were published.
- `route`: whether a person can act on this programme. `open_call`, `open_nomination` or `entry` records carry who may apply and how; `nomination` and `invitation_only` records say plainly that there is no application route. A citation with no route is still worth keeping, but the record must not pretend otherwise.
- `sources[]`: every page used, and what it gave.
- `last_verified`: the date the links were last read.

## What is seeded

| Funder | Records | Reason types |
| --- | --- | --- |
| MacArthur Foundation (Fellows) | 47 | selection_citation |
| Coefficient Giving (formerly Open Philanthropy) | 9 | funder_rationale, purpose_statement |
| Bill & Melinda Gates Foundation | 4 | purpose_statement |
| US National Science Foundation | 6 | project_abstract |
| William and Flora Hewlett Foundation | 4 | purpose_statement |
| Alfred P. Sloan Foundation | 3 | purpose_statement |
| European Commission (Horizon Europe, via CORDIS) | 2 | project_abstract |
| John S. and James L. Knight Foundation | 5 | purpose_statement |
| Infosys Science Foundation (India) | 2 | selection_citation |
| International Mathematical Union (Fields Medal) | 2 | selection_citation |
| Nobel Foundation | 1 | selection_citation |
| Norwegian Academy of Science and Letters (Abel Prize) | 1 | selection_citation |
| University of Bergen (Holberg Prize) | 1 | selection_citation |
| Hyatt Foundation (Pritzker Architecture Prize) | 1 | selection_citation |
| ACM (Turing Award) | 1 | selection_citation |
| Columbia University (Pulitzer Prizes) | 1 | selection_citation |
| Inamori Foundation (Kyoto Prize) | 1 | selection_citation |
| International Balzan Prize Foundation | 1 | selection_citation |
| Wolf Foundation | 1 | selection_citation |
| Shaw Prize Foundation | 1 | selection_citation |
| Right Livelihood Foundation | 1 | selection_citation |
| Wellcome Trust | 3 | project_abstract |
| European Innovation Council (EIC Accelerator) | 2 | purpose_statement |
| Echoing Green | 2 | project_abstract |
| BIRAC, Government of India | 2 | none_published |

The MacArthur block is the 2023 and 2022 classes, forty-seven Fellows, each with the Foundation's own citation. The Coefficient Giving block mixes older pages that explain the decision with newer pages that only state the purpose, typed accordingly. The BIRAC record exists because it is the honest Indian case: recipients are published, amounts and reasons are not.

## What this repo does not have

- **Reason at scale.** 77 records is a corpus of seeds, not coverage. The reason field exists funder by funder, and adding funders is manual work: each one needs its award pages read and its reason typed honestly.
- **India beyond names.** ANRF, DST and BIRAC publish awardee lists in PDFs without amounts or rationale.
- **Open calls.** This is an award ledger. The live opportunity side is better served by India Grants, GrantNav and the funder's own site.
- **Any inferred reason.** Where a funder is silent, the record says so.

## Contributing

Read `CONTRIBUTING.md`. The short version: one award per record, every reason traceable to a URL the funder published, and `none_published` when there is no such statement.

## Licence

Data and text: CC BY 4.0. Quotes from funders remain theirs, reproduced with a link to the source.
