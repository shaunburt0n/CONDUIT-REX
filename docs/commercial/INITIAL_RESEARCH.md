# Initial commercial research — 28 November 2026

[Commercial index](README.md) · [Hypotheses](HYPOTHESES.md)

> [!IMPORTANT]
> Exploratory desk research, not a business plan. Commercial expansion is a distant possibility. The product lead explicitly prioritises building and using CONDUIT personally, obtaining genuine REX results, and evaluating those results before pursuing wider opportunities. None of the figures below are REX results, and no customer demand, willingness to pay or commercial viability has been established.

## Market evidence

**Established adopters.** The FinOps Foundation's 2026 survey reports that 98% of its relevant respondents manage AI expenditure, compared with 63% in 2025 and 31% in 2024. [S1] This supports investigation of cost-management needs within the FinOps audience; the sample is not representative of every business, and AI expenditure includes more than LLM inference. No willingness to buy REX is established.

**Emerging adopters.** The UK government's survey (3,503 interviews, January–April 2026) reports AI adoption of 32%, up from 16% in 2025. Skills/knowledge limitations affected 67% of adopters and 78% of those planning adoption. Of businesses able to estimate AI spending, 47% reported none in 2025. The report also identifies implementation effort as an important cost barrier. [S2] This supports a future consultative, use-case-led proposition, but also challenges a universal savings pitch: many businesses have little direct expenditure to reduce.

ONS analysis finds relatively shallow uptake among adopting businesses with at least ten employees, with efficiency and productivity important motivations. [S3] Definitions and populations differ across surveys; these observations cannot be combined into a market-size estimate.

**Consumer market.** The lead hypothesises that organisational-scale repeatable expenditure is the stronger commercial case. Free and bundled alternatives may limit consumer willingness to pay. This is not demonstrated by the sources above, which principally concern businesses. Individual power users or small teams could be exceptions.

## Technical competition

[etchplan](https://github.com/Egoist-Machines/etchplan) is a particularly close comparator: local trace mining, compilation of repeated agent workflows into deterministic routines, audit records and fallback. Its published results acknowledge difficulty parameterising free-text coding operations. [S4, S5] These are project-reported capabilities, not independent test results. The project must demonstrate incremental value over existing workflow compilation, reusable tools, caching and model routing. Do not claim uniqueness.

Other competitor leads from prior discussions require individual verification before relying on claims. No exhaustive search, patent review, maintainer audit, installation or independent benchmark has been performed.

## Managed delivery — future option only

OpenRouter advertises consolidated enterprise invoicing, workspace/key/member budgets and bring-your-own-key access. [S6, S7] This shows a precedent for unified inference administration, not demand for the proposed managed tier. A gateway could be a partner or competitor; compare fees, service dependency, privacy and contractual terms later.

OpenAI's Services Agreement distinguishes API integration into customer applications from prohibited trading or transferring of API keys. [S8] Prefer investigating customer-owned accounts and supported delegated administration before supplier-funded usage or resale arrangements. Actual provider contracts, access controls, processing arrangements, credit risk and support costs would require separate assessment. No managed service is authorised or scheduled.

## Illustrative cost comparison — not a forecast

Microsoft's UK pricing lists Microsoft 365 Copilot Business at a promotional £13.80/user/month, originally £16.10, paid annually excluding VAT; an eligible base plan is required, and included Copilot Chat may already meet some needs. [S9] OpenAI lists standard GPT-6.2 Sol rates of $2 per million uncached input tokens and $10 per million output tokens for the applicable context tier. [S10] Both are snapshots, not guaranteed prices.

**Scenario assumptions, not measured:** 100 removable paid seats at £16.10/month; 240 workdays/year; each request uses 3,000 uncached input and 600 billed output tokens; illustrative exchange rate £0.75 per $1. Inference cost per request = (3,000 × 2 + 600 × 10) / 1,000,000 × 0.75 = £0.009. Hypothetical 25% REX reduction in inference spend, £3,000 one-off licence, £2,000 initial onboarding and £2,000 annual operating cost for either API alternative. These are invented inputs, not a pricing proposal or performance target.

| Daily requests per employee | Paid seats/year | API inference/year | API + REX inference/year | API only year 1 total | API + REX year 1 total |
|---:|---:|---:|---:|---:|---:|
| 5 | £19,320 | £1,080 | £810 | £5,080 | £7,810 |
| 20 | £19,320 | £4,320 | £3,240 | £8,320 | £10,240 |
| 80 | £19,320 | £17,280 | £12,960 | £21,280 | £19,960 |

Subsequent annual API-only totals are inference plus £2,000; API+REX totals are reduced inference plus £2,000. At 20 requests/day the incremental REX saving is £1,080 annually; simple payback on the hypothetical £3,000 licence is 2.78 years, assuming equal operating costs and sustained savings. At 5 requests/day payback is 11.11 years; at 80 it is 0.69 years. Lower usage weakens the REX-specific case despite possible savings from switching billing models.

Only include seats actually removable. The comparison excludes VAT, retained base subscriptions, replacement of native suite functionality, search/voice/image/tool fees, variable context, cache discounts, price and exchange-rate changes, and additional security/administration. Real costs may be substantially different. Free chat or selective paid seats could win. Managed service charges are not included. Compare equivalent tasks, quality and controls, not just price.

## Evidence needed first

Collect personal CONDUIT baselines, operation frequency, eligible spend, reusable utilisation, cost per successful task, latency, quality, fallback/retry and development/maintenance effort. Establish savings net of all routing and validation costs; separate billing-model changes, model choice and caching from REX itself. No extrapolation to customers until real evidence exists and the product lead decides to revisit the topic.

## Sources

Accessed 28 November 2026. Public sources and vendor documentation; all cited prices and capabilities must be rechecked before later reliance.

- S1 — [FinOps Foundation, State of FinOps 2026](https://data.finops.org/).
- S2 — [UK government, AI adoption survey 2026: executive summary](https://www.gov.uk/government/publications/ai-adoption-survey-2026/ai-adoption-survey-report-2026-executive-summary), published 29 October 2026.
- S3 — [ONS, Artificial intelligence in UK businesses: 2023 to 2026](https://www.ons.gov.uk/businessindustryandtrade/business/businessservices/articles/artificialintelligenceinukbusinesses/2023to2026).
- S4 — [Egoist Machines, etchplan repository](https://github.com/Egoist-Machines/etchplan).
- S5 — [etchplan, project-reported results](https://github.com/Egoist-Machines/etchplan/blob/main/docs/results.md).
- S6 — [OpenRouter enterprise gateway](https://openrouter.ai/enterprise).
- S7 — [OpenRouter pricing](https://openrouter.ai/pricing).
- S8 — [OpenAI Services Agreement](https://openai.com/policies/services-agreement/).
- S9 — [Microsoft 365 Copilot UK plans and pricing](https://www.microsoft.com/en-gb/microsoft-365-copilot/pricing).
- S10 — [OpenAI API pricing](https://developers.openai.com/api/docs/pricing).
