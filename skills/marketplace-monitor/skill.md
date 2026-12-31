---
name: marketplace-monitor
description: Monitors online marketplaces for specific products, compares prices, flags suspicious listings, and alerts the user to good deals.
category: productivity
trigger_keywords:
  - marketplace
  - online marketplace
  - deal
  - offer
  - track prices
  - price monitor
  - affordable
  - cheap
tools_required:
  - web_search
  - search_and_read
  - deep_research
  - set_reminder
  - save_to_memory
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
- Search each marketplace with `search_and_read`.
- Record the price, condition, seller, location, and description of each listing.
- Use `deep_research` to compare prices and analyze the market.

### 3. Look for signs of fraudulent listings
- The price is more than 30% below market value, the seller is new, or the seller has no reviews.
- The listing uses stock photos in place of photos of the item, or the description is vague.
- The seller insists on a bank transfer, refuses returns, or pressures the buyer to act quickly.

### 4. Prepare the report
Organize the results in a table.

| Platform | Price | Condition | Seller | Rating | Risk |
|----------|-------|-----------|--------|--------|------|

### 5. Schedule recurring checks
- Use `set_reminder` to schedule daily or weekly checks.
- Use `save_to_memory` to keep a price history.

## Common pitfalls
- Many marketplaces block scraping. Try different search terms with `search_and_read`.
- Prices can vary considerably by time of day and day of the week.
- Some listings require a login, particularly on Facebook.
- Account for currency differences when comparing international listings.

## Quality criteria
- The search covers at least three marketplaces.
- The report includes a reference market price.
- Each listing has a risk assessment.
- The results appear in a structured table.

## Example requests
- “Watch Facebook Marketplace for low-priced RTX 5090 graphics cards.”
- “Monitor eBay for cheap iPhone 16 Pro deals.”
- “Find the best deals on a PS5 Pro on Kleinanzeigen.”
