# OceanCast — Fast-Track Project Plan

> **Owner:** Hana Burkart  
> **Target effort:** 5–7 hours per week  
> **Planning horizon:** About 6 focused weeks, with a 1–2 week buffer  
> **Primary goal:** Build and deploy a polished Oʻahu beach-conditions comparison app that strengthens a rising SWE senior’s resume.

## Product summary

OceanCast helps users compare selected Oʻahu beaches and find promising time windows for shelling or snorkeling based on what matters to them that day.

Examples of user priorities:

- Calmest surf
- Lowest wind
- Lowest rain chance
- Recent swell activity
- Preferred tide
- No tide preference

OceanCast combines public surf, swell, tide, weather, and advisory data in one mobile-friendly interface. It does **not** claim that the ocean is safe or that shells will be present.

> **Core product statement:** OceanCast is a personalized Oʻahu beach-planning app that ranks selected locations based on the user’s current priorities instead of making them interpret separate surf, tide, wind, and weather forecasts.

---

## Locked MVP scope

### Activities

- Shelling
- Snorkeling

Surfing is not part of the first release, although the interface may borrow familiar design patterns from surf-forecasting apps.

### Initial beaches

- Pōkaʻi Bay
- Mākaha
- Mākua
- Keawaʻula / Yokohama Bay

### Forecast experience

- Seven-day forecast
- Default summary rows at 6:00 AM, 12:00 PM, and 6:00 PM
- Hourly detail after opening a day
- Previous 48–72 hours of swell history
- Surf and swell
- Wind
- Tide
- Weather and rain probability
- Official advisories
- Data-source and freshness timestamps

### Personalization

- User selects multiple beaches
- User selects one primary goal
- Optional secondary preferences
- “I don’t care” supported for tide, wind, and rain
- OceanCast ranks selected beaches and time windows
- Results include a plain-English explanation
- No unexplained universal numeric score

### Accounts and storage

- No user accounts in the MVP
- Selected beaches and preferences saved in browser local storage
- PostgreSQL stores normalized source data, cache metadata, and optional forecast snapshots

---

## Technical stack

### Frontend

- React
- Vite
- TypeScript
- Responsive CSS or Tailwind CSS
- Lightweight charting only where useful

### Backend

- Python
- FastAPI
- Pydantic
- SQLAlchemy
- Alembic

### Data and infrastructure

- PostgreSQL
- Docker Compose
- Pytest
- GitHub Actions
- Official NOAA, NWS, and Hawaiʻi data sources first
- One reputable third-party marine API only if official sources cannot support useful location-level surf information

### Deployment

- Static React frontend
- Containerized FastAPI service
- Managed PostgreSQL
- Scheduled ingestion or refresh job
- Free services during development
- Up to approximately $10 per month temporarily for a reliable public demo

---

## Deliberately out of scope

- A custom machine-learning forecast model
- Every beach on Oʻahu
- Native iOS or Android applications
- User accounts
- Push notifications
- Live-camera hosting
- Social or community reports
- Advanced bathymetry modeling
- Guaranteed shell predictions
- Ocean-safety claims
- Scraping Surfline or depending on unofficial Surfline endpoints

---

## High-level architecture

```text
Official and approved data sources
    ├── Surf / swell forecast
    ├── Buoy observations
    ├── Tide predictions
    ├── NWS weather forecast
    └── Official advisories
              │
              ▼
     Scheduled ingestion and API clients
              │
     Validation, normalization, caching
              │
              ▼
           PostgreSQL
              │
              ▼
           FastAPI
    ├── Unified condition responses
    ├── Beach comparison
    ├── Priority-based ranking
    ├── Explanations
    └── Health and freshness endpoints
              │
              ▼
     React mobile-first frontend
    ├── Seven-day overview
    ├── 6 AM / noon / 6 PM table
    ├── Beach comparison
    ├── Hourly detail
    └── Tide, weather, history, alerts
```

---

## Definition of done

The MVP is complete when:

- [ ] A user can select at least two supported beaches.
- [ ] A user can select a primary condition priority.
- [ ] Tide, wind, and rain can be ignored.
- [ ] OceanCast compares the same requested period across selected beaches.
- [ ] The app displays a seven-day forecast.
- [ ] Each day has 6 AM, noon, and 6 PM summaries.
- [ ] The user can open hourly detail.
- [ ] Surf, swell, wind, tide, weather, and advisories are shown.
- [ ] The previous 48–72 hours of swell observations are available.
- [ ] Ranking results explain why one location was placed above another.
- [ ] Source names and last-updated timestamps are visible.
- [ ] Missing or stale source data is handled gracefully.
- [ ] The frontend is usable on a phone-sized screen.
- [ ] The application runs locally with documented commands.
- [ ] Automated tests run in GitHub Actions.
- [ ] The project is deployed publicly.
- [ ] The repository includes an architecture diagram and polished README.
- [ ] Resume bullets use only measured, supported results.

---

# Development phases

## Phase 1 — Repository foundation and data feasibility

**Goal:** Confirm that every number planned for the interface has a defensible source before building the product.

**Estimated effort:** 5–7 hours

### Deliverables

- Public GitHub repository
- Initial backend and frontend scaffolds
- Local PostgreSQL container
- Basic CI workflow
- Data-source audit for all four beaches
- Verified sample responses from candidate APIs
- Initial source-to-beach mapping
- Decision record confirming the MVP data strategy

### Exit criteria

- [ ] Each beach has coordinates.
- [ ] Each beach has a selected surf or wave source.
- [ ] Each beach has a selected tide station.
- [ ] Each beach has a valid NWS forecast point or grid.
- [ ] Official advisories have a known source.
- [ ] Forecast horizons and update frequencies are documented.
- [ ] API-key and rate-limit requirements are documented.
- [ ] At least one real sample response has been inspected from each source type.
- [ ] Known geographic limitations are documented honestly.
- [ ] A go/no-go decision has been made for each candidate source.

## Phase 2 — Data ingestion and PostgreSQL

**Goal:** Build reliable, repeatable ingestion and normalized storage.

**Estimated effort:** 6–8 hours

### Deliverables

- SQLAlchemy models
- Alembic migrations
- Source-specific API clients
- Normalized forecast and observation tables
- Idempotent ingestion and upserts
- Freshness metadata
- Validation for units, timestamps, duplicates, and missing values
- Scheduled refresh command
- Unit and integration tests

### Exit criteria

- [ ] Re-running ingestion does not create duplicate records.
- [ ] All timestamps are stored consistently.
- [ ] Forecast issue time and valid time remain separate.
- [ ] Source units are normalized.
- [ ] Failed source calls produce useful logs.
- [ ] Stale data is detectable.
- [ ] Test fixtures do not require live network calls.

## Phase 3 — Unified FastAPI service and ranking logic

**Goal:** Turn normalized source data into one stable API for the frontend.

**Estimated effort:** 5–7 hours

### Planned endpoints

```text
GET /health
GET /locations
GET /locations/{location_id}/forecast
GET /locations/{location_id}/history
GET /compare
GET /advisories
```

### Deliverables

- Pydantic response schemas
- Unified forecast response
- Beach comparison endpoint
- Priority-based ranking
- “I don’t care” handling
- Plain-English ranking explanations
- Caching and graceful fallback behavior
- OpenAPI documentation
- API tests

### Exit criteria

- [ ] The frontend never needs to call NOAA or NWS directly.
- [ ] The same timestamps are compared across locations.
- [ ] Ranking is deterministic and testable.
- [ ] Missing criteria do not silently distort rankings.
- [ ] Every recommendation includes supporting condition values.
- [ ] The API never labels conditions as safe.

## Phase 4 — React mobile interface

**Goal:** Build the user-facing experience that makes OceanCast distinct.

**Estimated effort:** 7–9 hours

### Core screens

1. Location and preference selection
2. Ranked beach comparison
3. Beach forecast detail
4. Charts and recent-swell history
5. Beach information and official advisories

### Deliverables

- Mobile navigation
- Seven-day horizontal forecast strip
- 6 AM / noon / 6 PM table
- Color-coded condition summaries
- Expandable hourly detail
- Tide and weather display
- Recent-swell chart
- User-priority controls
- Local-storage persistence
- Loading, stale-data, empty, and error states

### Exit criteria

- [ ] The main workflow works at phone width.
- [ ] Color never implies universal safety.
- [ ] The active ranking priority is always visible.
- [ ] Tide and weather are easy to find.
- [ ] Users can understand why a beach ranked first.
- [ ] No desktop-only interaction is required.

## Phase 5 — Testing, CI, deployment, and monitoring

**Goal:** Make the system reliable and publicly accessible.

**Estimated effort:** 5–7 hours

### Deliverables

- Backend unit tests
- API integration tests
- Basic frontend tests
- GitHub Actions
- Production Dockerfiles
- Hosted frontend
- Hosted backend
- Managed PostgreSQL
- Scheduled refresh job
- Health endpoint monitoring
- Data-freshness checks
- Deployment documentation

### Exit criteria

- [ ] Pull requests cannot merge with failing CI.
- [ ] The deployed app survives a temporary upstream API failure.
- [ ] Stale data is visible rather than silently presented as current.
- [ ] Environment secrets are not committed.
- [ ] A new developer can run the project from the README.
- [ ] The demo URL is publicly reachable.

## Phase 6 — Portfolio polish

**Goal:** Make the finished work easy for recruiters and interviewers to understand.

**Estimated effort:** 4–6 hours

### Deliverables

- Polished README
- Architecture diagram
- Data-source documentation
- Ranking-method documentation
- Screenshots or GIF
- Short demo video
- Known-limitations section
- Decision log
- Final test and deployment statistics
- Accurate resume bullets

### Exit criteria

- [ ] The README explains the problem before listing technologies.
- [ ] The architecture can be understood in under two minutes.
- [ ] The demo workflow is obvious.
- [ ] Technical tradeoffs are documented.
- [ ] No unverified performance claims appear.
- [ ] Resume bullets include only actual measured results.

---

# GitHub project board

## Recommended columns

```text
Backlog → Ready → In Progress → Blocked → Review → Done
```

## Working rules

- Keep only one substantial card in **In Progress**.
- Move a card to **Review** when its acceptance criteria pass locally.
- Move a card to **Done** only after its code or document is committed.
- Record blockers directly in the issue.
- Prefer cards that take 30–120 minutes.
- Split a card when it grows beyond one focused work session.
- Use pull requests for major changes, even when working alone.

## Recommended labels

### Phase labels

- `phase-1`
- `phase-2`
- `phase-3`
- `phase-4`
- `phase-5`
- `phase-6`

### Work-type labels

- `data`
- `backend`
- `frontend`
- `database`
- `infrastructure`
- `testing`
- `documentation`
- `design`
- `bug`

### Priority labels

- `priority:p0` — blocks the current phase
- `priority:p1` — required for the MVP
- `priority:p2` — useful but deferrable

---

# Phase 1 Kanban backlog

## P1-01 — Finish repository setup

**Estimate:** 30 minutes

- [x] Create the repository under the personal GitHub account.
- [x] Make the repository public.
- [x] Rename the repository to OceanCast.
- [x] Add this project plan under `docs/`.
- [ ] Confirm the repository has a README.
- [ ] Confirm the repository has a Python `.gitignore`.
- [ ] Confirm the repository has an MIT license.
- [ ] Create the GitHub Project board.

**Acceptance criteria:** repository is accessible, default branch is `main`, initial documentation is committed, and the Project board is linked.

## P1-02 — Scaffold the FastAPI backend

**Estimate:** 45 minutes

- [ ] Create `backend/`.
- [ ] Create `backend/src/oceancast/`.
- [ ] Add `pyproject.toml`.
- [ ] Add FastAPI, Uvicorn, Pydantic, SQLAlchemy, Alembic, HTTPX, and Pytest.
- [ ] Add `GET /health`.
- [ ] Add one health-endpoint test.

**Acceptance criteria:** the server starts, `/health` returns HTTP 200, and the backend test passes.

## P1-03 — Scaffold the React frontend

**Estimate:** 45 minutes

- [ ] Create `frontend/` using React, Vite, and TypeScript.
- [ ] Remove the default demo content.
- [ ] Add a simple OceanCast landing screen.
- [ ] Add mobile viewport styling.
- [ ] Add formatting and lint commands.

**Acceptance criteria:** the frontend starts, the OceanCast title appears, the layout works around 390 px width, and linting passes.

## P1-04 — Add local PostgreSQL with Docker Compose

**Estimate:** 45 minutes

- [ ] Create root-level `docker-compose.yml`.
- [ ] Add a PostgreSQL service.
- [ ] Add a persistent named volume.
- [ ] Add `.env.example`.
- [ ] Add backend database configuration.
- [ ] Confirm the backend can connect.

**Acceptance criteria:** PostgreSQL starts, data survives restart, no passwords are committed, and the backend connection succeeds.

## P1-05 — Create the beach catalog

**Estimate:** 45 minutes

Create:

```text
configs/locations.yaml
docs/location-catalog.md
```

For each launch location, document the display name, stable ID, latitude, longitude, region, shoreline exposure, candidate forecast sources, and known caveats.

**Acceptance criteria:** all four locations have coordinates and stable IDs, and uncertain facts are labeled honestly.

## P1-06 — Audit candidate data sources

**Estimate:** 2 hours

Create:

```text
docs/data-source-audit.md
```

For every source, verify documentation, authentication, forecast horizon, update frequency, geographic resolution, timezone behavior, units, rate limits, attribution, historical availability, sample fields, missing-data behavior, and beach-level suitability.

**Acceptance criteria:** every MVP metric has a planned source, real sample responses have been inspected, weak geographic mappings are documented, and no implementation depends on scraping Surfline.

## P1-07 — Build API feasibility scripts

**Estimate:** 1 hour

Create:

```text
backend/scripts/check_weather_source.py
backend/scripts/check_tide_source.py
backend/scripts/check_wave_source.py
```

**Acceptance criteria:** each script runs independently, handles errors clearly, prints a normalized summary, and produces sanitized fixtures without credentials.

## P1-08 — Add basic continuous integration

**Estimate:** 30 minutes

Create `.github/workflows/ci.yml` to run backend tests, frontend linting, and the frontend build on pushes and pull requests.

**Acceptance criteria:** the workflow passes on `main`, fails when a test is intentionally broken, and does not require production secrets.

## P1-09 — Record architecture decisions

**Estimate:** 30 minutes

Create `docs/decision-log.md` and record the major choices: React, FastAPI, PostgreSQL, no custom ML model in the MVP, four west-side locations, official data first, user-controlled ranking priorities, no universal visible score, and no user accounts.

## P1-10 — Complete the Phase 1 review

**Estimate:** 30 minutes

Review whether all forecast fields can be sourced, whether each beach is represented honestly, whether a third-party source is needed, whether seven-day and recent-swell data are available, and whether alerts are reliable enough.

Add one of the following to `docs/data-source-audit.md`:

```text
Phase 1 recommendation: GO
Phase 1 recommendation: GO WITH CHANGES
Phase 1 recommendation: NO-GO
```

Do not begin Phase 2 ingestion tables until this review is complete.

---

## Running project metrics

Track only real numbers after they exist:

- Number of integrated data sources
- Number of supported beaches
- Forecast records ingested
- Successful scheduled refresh rate
- Data freshness
- Duplicate records prevented
- API response latency
- Automated test count
- Test coverage
- CI execution time
- Deployment uptime during a measured period
- Upstream API failure cases handled

Do not place placeholder numbers in the README or resume.

---

## Initial decision log

| ID | Decision | Rationale |
|---|---|---|
| DEC-001 | Build a data platform rather than a custom forecast model | Complements existing ML and RL experience with production engineering |
| DEC-002 | Use React, Vite, and TypeScript | Provides control over a polished, mobile-first forecast interface |
| DEC-003 | Use FastAPI | Strong Python API ecosystem and clear OpenAPI documentation |
| DEC-004 | Use PostgreSQL | Demonstrates relational design, SQL, migrations, and operational storage |
| DEC-005 | Launch with four west-side locations | Keeps the project personally useful and geographically focused |
| DEC-006 | Rank selected locations by current user priorities | Differentiates OceanCast from a conventional single-location forecast page |
| DEC-007 | Make tide and other criteria optional | User priorities vary by activity and trip |
| DEC-008 | Avoid a universal visible score | Prevents false precision and keeps explanations understandable |
| DEC-009 | Use official sources first | Improves credibility, attribution, and maintainability |
| DEC-010 | Limit the MVP to a focused deployment | A finished public system is more valuable than an unfinished broad platform |

---

## Immediate next action

Finish **P1-01 — Repository setup**, then move to **P1-02 — Scaffold the FastAPI backend**.