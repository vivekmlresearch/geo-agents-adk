# Geo Agent


## 0. Product Management

## A. Product Vision and Merchant Value: Product Vision — AI-Powered Merchant Discovery and Growth

**Product objective:** Transform geospatial intelligence into trusted, actionable recommendations that help small and medium-sized businesses improve consumer discovery.

**Customer problem:** Merchants may lack the analytical capabilities to understand local competition, listing quality, consumer discovery patterns and opportunities to improve their digital presence.

**Proposed solution:** Extend the existing Places Agent to combine aggregated geospatial intelligence, eligible merchant attributes and AI-driven recommendations into guided workflows.

**Consumer value:** Relevant, accurate and useful local business discovery.

**Merchant value:** Better visibility into discovery opportunities and specific actions to improve business information and customer engagement.

**North-star metric:** Incremental qualified consumer-to-merchant interactions per eligible active merchant, supported by controlled experimentation.

**Product principle:** Optimize measurable consumer and merchant value rather than AI feature usage alone.


## B. Two-Sided Marketplace Experimentation: Product Experimentation — Merchant Growth vs. Consumer Trust

**Hypothesis:** Providing actionable, grounded merchant recommendations improves merchant participation and qualified discovery without reducing consumer relevance.

**Control group:** Merchants receive the existing analytics experience.

**Treatment group:** Merchants receive AI-generated insights and prioritized recommended actions.

**Primary metric:** Incremental qualified consumer-to-merchant interactions.

**Secondary metrics:** Merchant activation, recommendation adoption, action completion and 90-day retention.

**Consumer guardrails:** Discovery relevance, misleading information reports, negative feedback and user satisfaction.

**Experiment design:** Randomized controlled trials where feasible, with geographic clustering or marketplace-level experimentation to account for traffic displacement and interference between merchants.

**Decision framework:** Scale only when incremental merchant value is statistically supported and predefined consumer trust guardrails are satisfied.



## C. AI-Powered Merchant Insights and Guided Actions: Merchant Insights — From Geospatial Data to Guided Actions

**Illustrative scenario:** An independent café wants to understand opportunities to improve local consumer discovery.

**Step 1 — Discover:** Analyse permitted, aggregated place-density and geographic context.

**Step 2 — Diagnose:** Identify potential discovery limitations using eligible merchant data, such as missing business attributes or incomplete information.

**Step 3 — Recommend:** Generate grounded suggestions, including improving listing completeness or updating inaccurate business attributes.

**Step 4 — Explain:** Present supporting evidence, confidence levels, limitations and expected outcomes without claiming unsupported demand forecasts.

**Step 5 — Act:** Allow the merchant to accept, reject or complete each suggested action through an appropriate workflow.

**Step 6 — Evaluate:** Measure action adoption, incremental qualified discovery, merchant retention and consumer trust.

**Design principle:** Every AI recommendation must be explainable, actionable, measurable and reversible where applicable.


## D. Product KPI Tree: Product Metrics — Merchant Value Measurement

**North-star metric:** Incremental qualified consumer-to-merchant interactions per eligible active merchant.

| Dimension | Product KPI |
|---|---|
| Discovery | Incremental qualified merchant discovery |
| Activation | Percentage of eligible merchants completing onboarding |
| Engagement | Weekly active merchants using insights |
| Actionability | Recommended-action completion rate |
| Retention | 30/90-day merchant retention |
| Consumer trust | Relevant discovery satisfaction and misinformation reports |
| AI quality | Groundedness, recommendation usefulness and factual accuracy |
| Economics | Cost per accepted action and incremental qualified interaction |

**Measurement principles:** Establish clear baselines, distinguish correlation from causality, segment by merchant size and location, and monitor unintended marketplace redistribution effects.

**Launch criteria:** Define statistical power, minimum detectable effects, guardrail thresholds and acceptable inference costs before each experiment.


## E. SPM Product Roadmap: Product Roadmap — Merchant Intelligence Extension

| Phase | Objective | Deliverable |
|---|---|---|
| Discovery | Validate merchant pain points | Interviews, personas, opportunity assessment |
| MVP | Generate evidence-grounded merchant insights | Prototype using existing Places Agent |
| Guided actions | Convert insights into merchant workflows | Prioritized recommendations and action tracking |
| Experimentation | Measure incremental merchant value | Controlled experiments and KPI dashboard |
| Expansion | Improve personalization and adoption | Cohort-specific recommendations and product iterations |
| Scale | Optimize reliability and unit economics | Cost controls, monitoring and phased rollout |

**Prioritization:** Evaluate each feature using expected consumer value, merchant impact, confidence in the evidence, engineering effort, privacy implications and inference costs.

**Strategic trade-off:** Prioritize high-confidence, low-friction merchant actions over sophisticated AI features that cannot demonstrate measurable customer impact.


# 1. Technical


Multi-agent geospatial analytics on Google Cloud. Ask about places, traffic and street assets and see the answer on Google Maps.

Built with Agent Development Kit (ADK), Gemini, BigQuery and Google Maps Platform, following the architecture of Google's [Geospatial Analytics Playground](https://cloud.google.com/blog/products/data-analytics/build-geospatial-ai-agents-with-adk-skills-on-google-cloud). 

Built on Google ADK, the system uses a geo_router LLM agent that calls transfer_to_agent to hand each query to a Places, Roads or Street View sub-agent. Loads its SKILL.md instructions through SkillToolset, retrieves context from its isolated knowledge domain (local files by default, Agent Search when configured) and calls typed function tools: parameterised, cost-capped BigQuery SQL in live mode or synthetic data in demo mode, plus Gemini vision with a structured output schema for live image inspection. Results are stored as GeoJSON layers in session state, which render_map turns into a Google Maps JavaScript page, while tool calls are logged for trajectory evaluation and can be traced in Cloud Trace through OpenTelemetry.


**Few Business/Product Questions:-**

**Existing Scinario's:-** Fragmented merchant intelligence, limited adoption of existing merchant tools, insufficient personalization, inaccurate AI-generated recommendations and difficulty establishing causal relationships between product interventions and merchant growth. Organizationally, engineering, ML, UX, operations and policy teams might have 0inconsistent success metrics, which needs further standarization.

Existing tools driven by strategic AI transformation, product innovation and merchant ecosystem expansion. Existing Geo Maps already serves more than a billion monthly users, creating a significant opportunity to improve consumer discovery and generate greater business value for small and medium-sized businesses (SMBs). The objective is to transform merchant interactions from passive business listings into intelligent, business experiences through AI-powered recommendations. Need to connect consumer behaviour, merchant economics, geospatial intelligence and generative AI. Independent product judgment, strong executive communication, commercial intuition, technical credibility and the ability to influence teams without direct organizational authorit

As commercial perspective required to transform geo merchant data into trustworthy, actionable products that create measurable value for merchants and consumers. Differentiation is the ability to connect merchant economics, geospatial intelligence, enterprise AI and commercial strategy within a single product vision.

1. First, describe a product for which independently owned customer discovery, product strategy, prioritization, launch and post-launch success metrics. What measurable business value did it generate? 

2. Second, how would design an experiment to increase SMB discovery on Geo Maps without reducing consumer satisfaction or unfairly redistributing traffic from other merchants? 

3. Third, suppose AI generated merchant recommendations achieve 95% factual accuracy but only 3% merchant action conversion. How would you determine whether the underlying problem is model quality, product design, merchant economics or recommendation relevance, and what would you prioritize?


**Success Criteria:**

The five proposed KPIs are incremental qualified consumer-to-merchant interactions attributable to product improvements; merchant activation and 90-day retention for AI-powered tools; merchant recommendation-to-action conversion rate; AI insight accuracy, groundedness and actionability; and consumer trust measured through discovery satisfaction, misleading recommendation rates and negative feedback. These metrics should be evaluated through controlled experiments, segmented merchant cohorts and longitudinal analysis. Success should be defined by incremental business outcomes rather than simply increasing AI usage, feature releases or merchant impressions. Actual numerical targets would need to setup a baselines.

## Contents

1. [Project status](#1-project-status)
2. [Functional overview](#2-functional-overview)
3. [Example questions](#3-example-questions)
4. [Geospatial concepts](#4-geospatial-concepts)
5. [Architecture](#5-architecture)
6. [How the agents work](#6-how-the-agents-work)
7. [Data and queries](#7-data-and-queries)
8. [Setup](#8-setup)
9. [Evaluation and tracing](#9-evaluation-and-tracing)
10. [Deployment](#10-deployment)
11. [Safety, cost and limits](#11-safety-cost-and-limits)
12. [Repository layout](#12-repository-layout)

## 1. Project status

| Part | Status |
|---|---|
| Tools, SQL construction, map rendering, skill files, eval set | Covered by offline tests in demo mode |
| ADK agents, `adk eval`, Colab notebook, Cloud Build, deployment | Written, not yet run |
| Live BigQuery queries, Agent Search, Gemini vision | Written, not yet run against real data |

Demo mode returns **synthetic data**. It is not real Google Maps data and no photo is inspected.

## 2. Functional overview

| Use case | Who it helps | Output |
|---|---|---|
| Place density | Retail and site planning | Where a type of business is concentrated |
| Road performance | Traffic and logistics teams | Which monitored corridors are slow or unreliable |
| Street asset audit | Infrastructure and field teams | Visible condition of poles and road signs, to prioritise site visits |

Flow of one request:

1. You ask a question.
2. The router picks the specialist for that dataset.
3. The specialist loads a skill, searches its own knowledge and queries data.
4. It draws the result on a map and explains it.

## 3. Example questions

| Ask | What it does | On the map |
|---|---|---|
| "Where are restaurants densest in central London?" | Counts places per H3 cell | Hexagons, darker where there are more |
| "Show cafe density around Shoreditch on a map." | Same, for cafes | Hexagons |
| "What are the worst bottlenecks near Westminster at peak hours?" | Ranks monitored roads by TTI | Green, amber and red roads |
| "Which roads near Canary Wharf are the most unpredictable?" | Ranks monitored roads by LOTTR | Green, amber and red roads |
| "Audit 3 road signs for legibility in central London." | Finds signs, then Gemini checks each photo | Pins with findings |
| "Check 2 utility poles in San Francisco for leaning." | Finds poles, then Gemini checks each photo | Pins with findings |

Supported areas: `central_london`, `westminster`, `canary_wharf`, `shoreditch`, `manhattan_midtown`, `san_francisco`. Coverage in live mode depends on your dataset subscriptions, so set the country dataset that matches the area.

## 4. Geospatial concepts

| Term | Meaning |
|---|---|
| Latitude, longitude | Position on Earth. BigQuery and GeoJSON take longitude first |
| GEOGRAPHY | BigQuery type for points, lines and polygons on the globe |
| `ST_DWITHIN` | True when two shapes are within a given number of metres |
| GeoJSON | JSON format used to pass shapes to the map |
| H3 | Grid of hexagonal cells. A higher resolution means smaller cells (this project allows 7 to 10, default 9) |
| Choropleth | Areas shaded by value |
| Polyline | A line through ordered points, used for road corridors |

Road metrics:

| Metric | Formula | Meaning | Green / amber / red |
|---|---|---|---|
| TTI | travel time / free-flow time | Congestion. 1.3 means 30% slower | below 1.15 / below 1.4 / 1.4 and above |
| LOTTR | 80th percentile time / median time | Unreliability | below 1.25 / below 1.5 / 1.5 and above |
| Delay | travel time - free-flow time | Extra seconds per trip | below 60 / below 180 / 180 and above |

## 5. Architecture

```mermaid
flowchart TD
  U[User: adk web or Colab Enterprise] --> R[geo_router]
  R --> P[places_agent]
  R --> T[roads_agent]
  R --> I[imagery_agent]
  P --> BQ[(BigQuery)]
  T --> BQ
  I --> BQ
  I --> GCS[(Cloud Storage images)]
  GCS --> V[Gemini vision]
  P & T & I --> K[Skills and domain knowledge]
  P & T & I --> M[Google Maps layers]
```

| Layer | Technology |
|---|---|
| Orchestration | ADK, router with three sub-agents |
| Model | Gemini (`GEMINI_MODEL`, default `gemini-flash-latest`) |
| Data | BigQuery with Google Maps Platform Geospatial Analytics datasets |
| Retrieval | Agent Search, one data store per domain, with a local fallback |
| Visualisation | Maps JavaScript API |
| Observability | OpenTelemetry to Cloud Trace, plus a local JSONL log |
| Delivery | Cloud Build, Agent Engine or Cloud Run |

## 6. How the agents work

| Agent | Skills | Tools |
|---|---|---|
| `geo_router` | none | Transfers to a specialist |
| `places_agent` | `bigquery-geospatial`, `api-analyticshub` | `search_places_knowledge`, `places_density`, `render_map` |
| `roads_agent` | `rmi-traffic-metrics-grounding`, `rmi-geospatial-resolver`, `rmi-dataviz` | `search_roads_knowledge`, `road_congestion`, `render_map` |
| `imagery_agent` | `analyze-utility-pole`, `vegetation-encroachment`, `surface-material-detection` | `search_imagery_knowledge`, `find_assets`, `inspect_asset`, `render_map` |

```mermaid
sequenceDiagram
  participant U as User
  participant R as geo_router
  participant A as Specialist
  participant D as BigQuery
  U->>R: Question
  R->>A: transfer_to_agent
  A->>A: load skill, search knowledge
  A->>D: parameterised query
  D-->>A: rows
  A->>A: store map layer, render_map
  A-->>U: answer and map
```

- **Skills** are `SKILL.md` files loaded on demand, so instructions stay short.
- **Knowledge** is separated by domain, so the roads agent does not read places notes.
- **Map layers** are kept in session state, one key per layer, then combined by `render_map`.
- **Errors** are returned to the model as readable messages so it can correct the call.

## 7. Data and queries

| Dataset | Table queried | Query behaviour |
|---|---|---|
| Places Insights | `places` | Uses `WITH AGGREGATION_THRESHOLD`, so small cells are hidden, not zero |
| Roads Management Insights | `historical_travel_time` | Groups by route. Default: peak hours, last 28 days |
| Street View Insights | `cropped_observations_latest` | Filters by asset type and distance. At most 20 results |

Image inspection tasks: `pole_audit`, `sign_legibility`, `vegetation`, `surface_material`. Each returns structured fields: material, condition, severity, observations and confidence.

## 8. Setup

### Demo mode

Needs Gemini access, but no dataset subscription.

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env            # set your project id
cp .env geo_agent/.env
gcloud auth application-default login
adk web .                       # choose geo_agent
```

Map only, with no cloud account: run `python scripts/demo.py`, then open `docs/index.html?key=YOUR_MAPS_KEY`.

### Live mode

<img width="1912" height="957" alt="image" src="https://github.com/user-attachments/assets/f5930d91-e1a0-43f0-bd25-2e2c8c20d8aa" />


1. Get access to the three datasets and subscribe in BigQuery sharing (Analytics Hub).
2. Register road routes with the Roads Selection API. Only registered routes have data.
3. In `.env`, set the dataset names and `GEO_AGENT_DEMO=0`, then copy it to `geo_agent/.env`.
4. Grant BigQuery Job User, BigQuery Data Viewer, Vertex AI User, Discovery Engine Viewer and Storage Object Viewer.
5. Place density uses CARTO's BigQuery H3 functions (`carto-os.carto`).

Optional retrieval: `BUCKET=my-bucket scripts/setup_rag.sh`.

<img width="1852" height="322" alt="image" src="https://github.com/user-attachments/assets/0a14bffb-32b6-4ab8-9f4e-465104c401e4" />


## 9. Evaluation and tracing

```bash
pytest -q tests
pip install "google-adk[eval]"
adk eval geo_agent evals/geo.evalset.json --config_file_path=evals/test_config.json --print_detailed_results
```

| Criterion | Checks |
|---|---|
| `tool_trajectory_avg_score` (in order, arguments ignored) | Right specialist, then knowledge search, query and map |
| `hallucinations_v1` | Claims are supported by tool results |
| `rubric_based_final_response_quality_v1` | Grounded figures, demo disclosure, metric named |

- Tool calls are logged to `outputs/trajectories.jsonl`.
- Score a logged run (delete the log first): `python evals/score_trajectories.py outputs/trajectories.jsonl roads_bottleneck`
- Cloud Trace: `adk web --otel_to_cloud .`
- CI: `gcloud builds submit --config cloudbuild.yaml`

## 10. Deployment

`scripts/deploy.sh agent_engine` or `scripts/deploy.sh cloud_run`. Deployment reads `geo_agent/.env` and `geo_agent/requirements.txt`. Keep Cloud Run private unless you add authentication.

For GitHub Pages, publish the `/docs` folder and restrict the Maps key to your Pages domain.

<img width="887" height="276" alt="image" src="https://github.com/user-attachments/assets/d4273693-d028-47ab-9f9d-97406d65e3bc" />


## 11. Safety, cost and limits

- SQL comes from fixed templates with bound parameters. The model cannot write SQL.
- Every query has a `maximum_bytes_billed` cap.
- No key is committed. A map generated with `GOOGLE_MAPS_API_KEY` set contains the key, so do not share that file.
- Vision output describes visible condition only. It is not an engineering inspection.
- Areas are a fixed list. Full-frame, panoramic and LiDAR tables are not queried yet.

## 12. Repository layout

```text
geo_agent/
  agent.py          router and specialists
  tools/            places, roads, imagery, mapping, retrieval, BigQuery
  skills/           SKILL.md files
  knowledge/        per-domain notes
  callbacks.py      tool log and error handling
  config.py         environment settings
evals/              eval set, criteria, trajectory scorer
tests/              offline tests
scripts/            demo, retrieval setup, deploy
notebooks/          Colab Enterprise notebook
```

# Design Thinking

## 13. Scaling the Multi-Agent Architecture to Million Users

To scale this geospatial multi-agent system to a million users, Need to adopt a user-centric, distributed, cost-efficient and reliability-first architecture.
1. Capacity Planning: Design for 500,000 daily queries, approximately 60 peak QPS and 350 LLM invocations per second, assuming 10% daily active users.
2. Distributed Architecture: Deploy stateless agent microservices on Cloud Run with global load balancing, horizontal autoscaling and regional redundancy.
3. Agent Orchestration: Leverage Vertex AI Agent Engine for managed execution, persistent sessions and independent scaling of specialist agents.
4. Intelligent Routing: Implement deterministic routing for frequent queries and Gemini-based semantic routing for complex geospatial reasoning.
5. Computational Efficiency: Utilize Memorystore, semantic caching and precomputed BigQuery materialized views to minimize redundant inference and database operations, subject to data licensing.
6. Geospatial Optimization: Implement spatial partitioning, S2 indexing, vector tiles and incremental GeoJSON rendering for efficient geospatial processing.
7. Asynchronous Processing: Integrate Pub/Sub and Cloud Tasks to decouple computationally expensive spatial analytics and multimodal workloads.
8. Reliability Engineering: Establish SLOs for P95 latency, 99.99% availability targets, fault isolation, circuit breakers and graceful degradation.
9. Security and Governance: Enforce IAM, tenant isolation, API quotas, Responsible AI evaluation, OpenTelemetry tracing and cost-per-query monitoring.
10. Design Thinking: Validate user journeys through progressive experimentation, A/B testing and phased scaling from 100 to one million users, continuously optimizing accuracy, latency, adoption and unit economics.


## 14. License

Copyright (c) 2026 vivekmlresearch. This project is released under the MIT License.

The license covers the code and documentation in this repository only. Any services used, models, datasets may return remain subject to their own terms.


