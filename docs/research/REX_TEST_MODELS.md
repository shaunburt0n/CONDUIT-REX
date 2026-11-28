# Low-cost inference candidates for REX testing

**Research snapshot:** 28 November 2026. **Status:** Shortlist, not an approved provider change or spending authorisation.

[Project README](../../README.md) · [Part 1 roadmap](../ROADMAP.md)

## Objective

Use inexpensive, repeatable API workloads to test CONDUIT's execution pipeline and REX instrumentation, tool dispatch, reuse, failure handling and cost measurement. Frontier reasoning quality is not the initial objective. Provider integration, model selection and expenditure remain subject to the product lead's approval; Claude leads technical integration.

## Candidate prices

Standard synchronous text inference, USD per million uncached input / billed output tokens. Dated list-price snapshot, not a quotation or benchmark.

| Model / provider | Input | Output | Illustrative 1,000 calls (GBP) | Source |
|---|---:|---:|---:|---|
| Solar Mini 4.5 Preview / Upstage | $0.01 | $0.04 | £0.05 | [Model pricing](https://console.upstage.ai/docs/models/solar-mini-4-5-preview) |
| Ministral 3 3B / Mistral | $0.10 | $0.10 | £0.30 | [API pricing](https://docs.mistral.ai/inference/pricing) |
| GPT-5 nano / OpenAI | $0.05 | $0.40 | £0.41 | [Model documentation](https://developers.openai.com/api/docs/models/gpt-5-nano) |
| GPT-OSS 20B / Groq | $0.075 | $0.30 | £0.39 | [Model documentation](https://console.groq.com/docs/model/openai/gpt-oss-20b) |
| Gemini 2.5 Flash-Lite / Google | $0.10 | $0.40 | £0.53 | [API pricing](https://ai.google.dev/gemini-api/docs/pricing) |
| Claude Haiku 5.5 / Anthropic | $0.10 | $0.50 | £0.60 | [Model documentation](https://platform.claude.com/docs/en/models/haiku-5-5/overview) |
| GPT-6 Luna / OpenAI | $0.10 | $0.50 | £0.60 | [Model documentation](https://developers.openai.com/api/docs/models/gpt-6-luna) |
| GPT-6.2 Sol / OpenAI | $2.00 | $10.00 | £12.00 | [Model documentation](https://developers.openai.com/api/docs/models/gpt-6.2-sol) |

Scenario: 3,000 input and 1,000 billed output tokens per call, 1,000 calls, illustrative GBP 0.75 per USD. Calculated as (3,000 × input rate + 1,000 × output rate) / 1,000,000 × 1,000 × 0.75. Excludes VAT, FX fees, caching, additional tool charges, gateway fees and retries. Model tokenisers, reasoning usage and completion lengths differ. Solar is a promotional preview price (90% off list); Haiku and Luna rates are applicable to shorter contexts. Recheck every price, model ID and availability at selection time. The Mistral price is carried forward from the initial comparison; its model-specific page could not be reopened during this documentation pass. 

## Free testing options

- [Groq GPT-OSS 20B](https://console.groq.com/docs/model/openai/gpt-oss-20b): free tier, published [limits](https://console.groq.com/docs/rate-limits) of 1,000 requests/day, 30/minute, 8,000 tokens/minute and 200,000 tokens/day at the snapshot date. Token limits may bind before request limits. Groq is an inference infrastructure provider, unrelated to xAI's Grok.
- [Gemini 2.5 Flash-Lite](https://ai.google.dev/gemini-api/docs/pricing): free tier subject to account, regional and usage limits and data-use terms. Use synthetic/non-sensitive inputs.
- [OpenRouter free models](https://openrouter.ai/collections/free-models/): free variants generally limited to 50 requests/day and 20/minute before qualifying credit purchases. Check model availability, routing, data policies and usage metadata. Do not buy credits without approval.

**Product lead preference:** exclude Grok/xAI from the provider/model shortlist, including gateway routing. Groq remains eligible.

## Recommended testing order (proposal)

1. Use local fixtures/mock providers for no-cost contract tests.
2. GPT-5 nano is the initial paid candidate because OpenAI is the first planned adapter, and nano supports function calling, structured outputs, streaming, and a versioned snapshot. Confirm snapshot availability and use a pinned ID when possible.
3. Groq's free GPT-OSS 20B is a strong candidate for later provider-independence testing. Gemini and other free options are alternatives.
4. Consider the cheapest preview models only if their tool schemas, usage reporting, availability and data terms fit; avoid unnecessary new adapters solely to save pennies. Sol is a higher-cost comparison/control, not the default for REX tests.

## REX measurement recommendation

Record actual billed cost separately from standard-rate equivalent cost (estimated), including provider, model/version, pricing snapshot, currency, pricing tier and usage provenance. Free-tier requests may have zero billed cost while still consuming tokens with a nonzero standard-price equivalent. Do not treat an estimated equivalent saving as realised cash savings. Distinguish reported token categories (including cache/reasoning when supplied), avoid double counting, and track quality, retries, tool calls, latency and fallback. Compare matched tasks within a pinned model configuration before attributing improvements to REX; cross-provider comparisons require accounting for different tokenisers and behaviours.

No live API calls, benchmarks, model selection, spending or integration are authorised by this note. No application changes.
