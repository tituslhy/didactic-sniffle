---
name: convert-currency
description: Convert an amount between currencies using live or historical rates. Use when asked what an amount is worth in another currency, or for an exchange rate on a date.
---

# Convert currency

Use the `get_exchange_rate` tool from this server. Behind a gateway it may carry a
prefix, such as `fx_get_exchange_rate`.

1. Identify the source and target currencies as ISO 4217 codes (USD, EUR, SGD, ...).
2. Call the exchange-rate tool with `currency_from`, `currency_to`, and `currency_date`
   (`latest`, or a date as `YYYY-MM-DD`).
3. Multiply the amount by `rates[<target>]` and round to 2 decimal places.
4. Report the converted amount, the rate used, and the rate's date from the response.

If the response has an `error` key, report it instead of guessing a rate.
