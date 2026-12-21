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
| _TBD_         | Comeet     | _UID pending_  |            |              |

The machine-readable version used by the ingestion code is [`data/companies.yaml`](../data/companies.yaml).

## Sources

### Greenhouse: Job Board API

- **Endpoint:** `GET https://boards-api.greenhouse.io/v1/boards/{board_token}/jobs`
  (add `?content=true` to include descriptions).
- **Auth:** none for read access (verified: the requests above used no credentials).
- **Terms:** _not yet reviewed._ Official docs: https://developers.greenhouse.io/job-board.html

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

### Comeet: Careers API

- **Endpoint:** `GET https://www.comeet.co/careers-api/2.0/company/{company_uid}/positions?token={token}`
- **Auth:** each company has a UID and a careers-API token, which are published on its
  Comeet careers page.
- **Terms:** _not yet reviewed._ Official docs: https://developers.comeet.com

## Usage policy for this project

- Read-only. We never submit applications.
- At most one refresh per company per scheduled run (a few times a day).
- Every job links back to the original posting, and the company stays the source of truth.
- No scraping of LinkedIn or any site without a documented public API.
