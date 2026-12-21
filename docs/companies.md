# Target companies and data sources

## Companies

Verified on 2026-12-21 by calling each source's public API. "Israel roles" counts postings
whose location mentions an Israeli city, so the totals change daily.

| Company       | ATS        | Board token    | Open roles | Israel roles |
|---------------|------------|----------------|-----------:|-------------:|
| Wiz           | Greenhouse | `wizinc`       | 83         | 29           |
| Riskified     | Greenhouse | `riskified`    | 51         | 20           |
| Similarweb    | Greenhouse | `similarweb`   | 40         | 15           |
| Payoneer      | Greenhouse | `payoneer`     | 100        | 22           |
| JFrog         | Greenhouse | `jfrog`        | 84         | 19           |
| AppsFlyer     | Greenhouse | `appsflyer`    | 46         | 21           |
| Cato Networks | Greenhouse | `catonetworks` | 113        | 45           |
| NICE          | Greenhouse | `nice`         | 156        | 18           |
| Via           | Greenhouse | `via`          | 181        | 22           |
| WalkMe        | Lever      | `walkme`       | 36         | 8            |

The machine-readable version used by the ingestion code is [`data/companies.yaml`](../data/companies.yaml).

## Sources

### Greenhouse: Job Board API

- **Endpoint:** `GET https://boards-api.greenhouse.io/v1/boards/{board_token}/jobs`
  (add `?content=true` to include descriptions).
- **Auth:** none for read access (verified: the requests above used no credentials).
- **Terms:** reviewed the [official API docs](https://docs.greenhouse.io/job-board.html) on
  2026-12-21. They are technical docs, not terms of use:
  - The API is described as giving a company access to its own offices, departments and
    published jobs, so it can build its own careers page. Third-party use is not mentioned:
    neither allowed nor forbidden.
  - "Requests may be rate limited for security and traffic reasons." No numbers are given.
  - No attribution requirement. Each job includes an `absolute_url` pointing to the original
    posting, which we use to link back.
  - Not yet reviewed: Greenhouse's general Terms of Service.

### Lever: Postings API

- **Endpoint:** `GET https://api.lever.co/v0/postings/{site}?mode=json`
- **Auth:** none for reading published postings. An API key is needed only for submitting
  applications, which this project doesn't do.
- **Terms:** from the [official API README](https://github.com/lever/postings-api):
  - The API "is designed to help you create a job site", meaning a company's own careers page.
  - "All job postings in the `published` state are publicly viewable. These jobs may be
    scraped by third parties."
  - Rate limits are documented only for application `POST` requests (2/sec). None are
    documented for reads.
  - CORS is allowed only from the company's own domains. This doesn't affect us, because we
    call the API from our backend, not from a browser.

### Comeet: not used

Comeet was a candidate source but is **excluded** because its terms don't allow this use.
From the [Comeet API Terms of Use](https://recruit-support.sparkhire.com/hc/en-us/articles/40045047401371-Terms-of-Use-for-Comeet-API),
reviewed on 2026-12-21:

- The API may be used only for and on behalf of the organization, for purposes Comeet
  defines. It's meant for a company to show its own jobs on its own site, not for
  aggregating jobs from many companies.
- It's forbidden to build a product that is similar to or competes with Comeet's API or
  platform, or to collect data with robots or crawlers beyond what the documented API allows.
- Comeet may block access without notice if it suspects misuse.

## Usage policy for this project

- Read-only. We never submit applications.
- At most one refresh per company per scheduled run (a few times a day).
- Every job links back to the original posting (Greenhouse `absolute_url`, Lever
  `hostedUrl`), and the company stays the source of truth.
- No scraping of LinkedIn or any site without a documented public API.
