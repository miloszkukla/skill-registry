---
name: marketplace-monitor
description: Compare listings and prices, flag suspicious offers, and schedule price checks on request.
trigger_keywords:
- marketplace
- price monitor
- track prices
- price alert
- compare prices
- best deals
- monitor eBay
- watch eBay
- Kleinanzeigen
- track the price
tools_required:
- web_search
- search_and_read
- set_reminder
- save_to_memory
category: productivity
priority: 5
success_count: 0
failure_count: 0
total_uses: 0
avg_score: 0.0
last_used: null
---
# Marketplace Monitor

## Task
Monitor online marketplaces for a specific product. Report prices, availability, and suspicious listings.

## Workflow

### 1. Identify the product and marketplaces
- Ask the user which product to track, such as an RTX 5090 or an iPhone 16 Pro.
- Identify relevant marketplaces, such as eBay, Facebook Marketplace, Kleinanzeigen, and Amazon.
- Find the current market price with `web_search`.

### 2. Research listings
- Use `search_and_read` with the product name and each marketplace's name.
- Record the price, condition, seller, location, and description of each listing.
- Compare prices for items in similar condition across marketplaces and against the current market price.

### 3. Look for signs of fraudulent listings
- The price is more than 30% below market value, the seller is new, or the seller has no reviews.
- The listing uses stock photos in place of photos of the item, or the description is vague.
- The seller insists on a bank transfer, refuses returns, or pressures the buyer to act quickly.

### 4. Prepare the report
Organize the results in a table.

| Platform | Price | Condition | Seller | Rating | Risk |
|----------|-------|-----------|--------|--------|------|

### 5. Arrange follow-up checks (optional)
- For a one-time comparison, provide the report without setting a reminder.
- Only if the user requests recurring checks, use `set_reminder` at the agreed time with `repeat="daily"` or `repeat="weekly"`. Include the product and marketplaces in the reminder. Explain that it prompts the user to run a new check.
- Only if the user requests a price history, use `save_to_memory` to record the date, product, marketplace, price, and currency.

## Common pitfalls
- Many marketplaces block scraping. Try different keywords with `search_and_read`.
- Prices can vary considerably by time of day and day of the week.
- Some listings require a login, particularly on Facebook.
- Account for currency differences when comparing international listings.

## Quality criteria
- The report covers at least three marketplaces unless the user specifies a narrower scope.
- The report includes a reference market price.
- Each listing has a risk assessment.
- The results appear in a structured table.

## Example requests
- “Watch Facebook Marketplace for low-priced RTX 5090 graphics cards.”
- “Monitor eBay for cheap iPhone 16 Pro deals.”
- “Find the best deals on a PS5 Pro on Kleinanzeigen.”
