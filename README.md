# Trifecta Consumer Health Statistics — Free JSON Feed

The **Trifecta Consumer Health Statistics** feed collects 43 statistics
on the U.S. household — debt, delinquency, income, saving, jobs,
sentiment and credit conditions — and publishes them as one JSON file.
Each statistic is carried as published by its source agency: the New
York Fed, the Federal Reserve, the Bureau of Economic Analysis, the
Bureau of Labor Statistics, Freddie Mac, the Energy Information
Administration and the University of Michigan. The statistics are
presented, with charts, on the Consumer Health page at
**https://trifectasignals.com/consumer-health**. All Trifecta feeds are
documented together on the [API page](https://trifectasignals.com/api).

![Trifecta Consumer Health Statistics — headline statistics card](preview.png)

## What the pack is

One file with the current value of every statistic on the Consumer
Health page, its as-of period, its source, and — for the 34 statistics
carried from FRED series — its full history in the same file. The
statistics are organized in the page's six sections:

| Section | What it covers |
| --- | --- |
| The Debt Levels | Household debt balances by type: total, mortgage, auto, student, credit card, HELOC. |
| Delinquency & Stress | Overall and serious delinquency, card and consumer-loan delinquency, mortgage delinquency, charge-offs, bank delinquency. |
| Debt vs Income & Savings | Debt service ratio, saving rate and total personal saving, debt-to-income, household net worth, median income, real disposable income, weekly earnings, M2. |
| Employment | Unemployment rate, payrolls, jobless claims, job openings, participation, hourly earnings, unemployment duration. |
| Spending & Discretionary | Retail sales, food services, vehicle sales, durable goods, consumer sentiment, gasoline and diesel prices. |
| Credit Conditions | Consumer credit (total, revolving, nonrevolving), credit card APR, auto loan rate, 30-year and 15-year mortgage rates. |

This feed is the statistics, not the score. The **Trifecta US Consumer
Health Score** — the monthly grade built for the Consumer Health page —
is published separately, as its own feed of monthly readings, on the
[API page](https://trifectasignals.com/api#consumer-health-score).

## The feed

```
GET https://trifectasignals.com/consumer-health-data.json
```

Plain JSON over HTTPS, no key, no signup. The file is rebuilt weekly
with Trifecta's econ data refresh; each statistic inside it carries its
own as-of period, because the source agencies publish on their own
schedules — weekly series (mortgage rates, fuel prices, jobless claims)
move most weeks, monthly series monthly, and the New York Fed's debt
and delinquency figures quarterly. Values are as published by the
source agencies, and the agencies revise their figures on their own
schedules.

A snapshot of the feed is committed in this repository as
[`consumer-health-data.json`](consumer-health-data.json) and refreshed
by a scheduled workflow. The live endpoint above is the source of
truth.

### Fields

Top level:

| Field | Type | Description |
| --- | --- | --- |
| `feed` | string | Feed name: `"Trifecta Consumer Health Statistics"`. |
| `url` | string | The Consumer Health page URL. |
| `endpoint` | string | This feed's URL. |
| `generatedAt` | string | When the file was generated (ISO 8601, UTC). |
| `note` | string | A note on revisions: values are as published by the source agencies, which revise on their own schedules. |
| `statistics` | array | The 43 statistics, in the page's order. |

Each entry in `statistics`:

| Field | Type | Description |
| --- | --- | --- |
| `key` | string | Stable identifier, e.g. `total-debt`, `unemployment`, `mortgage-rate`. |
| `name` | string | Display name, e.g. `"Total Household Debt"`. |
| `section` | string | The page section the statistic belongs to (see the table above). |
| `value` | number | The current value, in the statistic's own unit. |
| `valueFormatted` | string | The value as displayed on the page, e.g. `"$19.11T"`, `"4.1%"`. |
| `unit` | string | The unit of `value`, e.g. `"trillions of USD"`, `"percent"`. |
| `asOf` | string | The observation date of the current value (`YYYY-MM-DD`). |
| `asOfLabel` | string | The period as displayed, e.g. `"Q3 2026"`, `"Oct 2026"`, `"Week ending Nov 25, 2026"`. |
| `source` | string | The publishing source, e.g. `"NY Fed Household Debt and Credit"`, `"BLS via FRED UNRATE"`. |
| `frequency` | string | `weekly`, `monthly`, `quarterly` or `annual`. |
| `sourceUrl` | string | The source's page for the statistic (the FRED series page, or the NY Fed HHDC page). |
| `seriesId` | string | The FRED series id, on the 34 FRED-carried statistics. |
| `history` | array | The statistic's history as `{date, value}` points, on the 34 FRED-carried statistics — 7,717 points in total. |

### Sample (live values, trimmed)

```json
{
  "feed": "Trifecta Consumer Health Statistics",
  "url": "https://trifectasignals.com/consumer-health",
  "endpoint": "https://trifectasignals.com/consumer-health-data.json",
  "generatedAt": "2026-11-29T22:57:00Z",
  "statistics": [
    {
      "key": "total-debt",
      "name": "Total Household Debt",
      "section": "The Debt Levels",
      "value": 19.105,
      "valueFormatted": "$19.11T",
      "unit": "trillions of USD",
      "asOf": "2026-09-30",
      "asOfLabel": "Q3 2026",
      "source": "NY Fed Household Debt and Credit",
      "frequency": "quarterly",
      "sourceUrl": "https://www.newyorkfed.org/microeconomics/hhdc"
    },
    {
      "key": "unemployment",
      "name": "Unemployment Rate",
      "section": "Employment",
      "value": 4.1,
      "valueFormatted": "4.1%",
      "unit": "percent",
      "asOf": "2026-10-01",
      "asOfLabel": "Oct 2026",
      "source": "BLS via FRED UNRATE",
      "frequency": "monthly",
      "seriesId": "UNRATE",
      "history": [
        { "date": "2010-01-01", "value": 9.8 },
        "… 201 points in total …",
        { "date": "2026-10-01", "value": 4.1 }
      ]
    }
  ]
}
```

## Use it

Ready-to-run examples live in this repository:

- **Python** (standard library only): [`examples/python/consumer_health_data.py`](examples/python/consumer_health_data.py)
- **JavaScript** (Node 18+, built-in `fetch`): [`examples/javascript/consumer_health_data.mjs`](examples/javascript/consumer_health_data.mjs)

Each fetches the feed and prints the headline statistics — household
debt, delinquency, the debt service ratio, the saving rate,
unemployment, sentiment and the 30-year mortgage rate — each with its
as-of period and source.

## Ways people use it

- **Household-finance dashboards.** One request returns the whole
  board — debt, delinquency, saving, jobs and rates — each figure
  dated and sourced, instead of a dozen separate agency pulls.
- **Research and writing.** Every statistic carries its source and
  as-of period, so a figure quoted from the feed can be traced back
  to the publishing agency in one step.
- **Watching the turn.** The history arrays make it easy to see a
  statistic against its own past — delinquency against its
  pre-pandemic range, the saving rate against its history — rather
  than as a single month's print.

## FAQ

- **How often does it update?** The file is rebuilt weekly. Inside
  it, each statistic updates on its source agency's schedule:
  weekly series most weeks, monthly series monthly, the NY Fed
  figures quarterly. Each statistic's `asOf` says how current it is.
- **Where does the data come from?** The source agencies named in
  each statistic's `source` and `sourceUrl` — the NY Fed's Household
  Debt and Credit report, Federal Reserve and BEA/BLS series carried
  by FRED, Freddie Mac's PMMS, EIA fuel prices, and the University
  of Michigan's Surveys of Consumers.
- **Is this the Consumer Health Score?** No. This feed is the
  underlying statistics, published as the agencies report them. The
  score is a separate monthly reading with its own feed, documented
  on the [API page](https://trifectasignals.com/api).
- **What does it cost?** Nothing. No key, no signup.
- **Can I display it on my site or in my app?** Yes — see Terms
  below. The underlying figures belong to their source agencies;
  credit them where you can, as the feed itself does.
- **Is this financial advice?** No. The feed republishes public
  statistics for information. See Terms.

## Terms

The feed is free to read and display with a visible credit —
"Consumer Health Statistics by Trifecta Signals" — linking back to
https://trifectasignals.com/consumer-health. The statistics are the
work of their source agencies and are provided as published, as-is,
without warranty; they are not financial advice. The Trifecta Signals
name and logo are not licensed by this repository.

The example code in this repository is licensed under the MIT License —
see [LICENSE](LICENSE). The MIT License covers the code only, not the
feed data.

## More from Trifecta Signals

More free market tools, trackers, and research from Trifecta Signals
are collected on the [Resources page](https://trifectasignals.com/resources),
and every Trifecta feed is documented on the
[API page](https://trifectasignals.com/api). See also the companion
daily feeds, the
[Trifecta Fear Gauge](https://github.com/trifectasignals/fear-gauge-feed)
and the
[Trifecta Oscillator](https://github.com/trifectasignals/oscillator-feed).
