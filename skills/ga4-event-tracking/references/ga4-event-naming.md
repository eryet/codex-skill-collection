# Common GA4 Event Naming and Parameters (Web)

Use these guidelines when suggesting or reviewing GA4 events for HTML sites.

## Naming rules (practical)

- Use lower_snake_case (e.g., `button_click`, `nav_signup_click`).
- Start with a letter; use only letters, numbers, and underscores.
- Keep names short and action-oriented (verb + object).
- Prefer stable, semantic names over UI text (avoid language-specific labels).
- Avoid spaces, hyphens, and punctuation.
- Limit name length to about 40 characters.

## Common event name patterns

- `button_click`
- `cta_click`
- `nav_click`
- `form_submit`
- `file_download`
- `outbound_click`
- `search`
- `sign_up`
- `login`

## Recommended parameters (typical web usage)

- `event_category`: Grouping label (legacy style; still OK if you need it)
- `event_label`: Human-readable label for the element or context
- `link_text`: Visible text of a link or button
- `link_url`: URL for a link click
- `content_type`: Content type (e.g., `blog`, `product`)
- `item_id`: Item identifier
- `item_name`: Item name
- `value`: Numeric value (use with `currency` when relevant)
- `currency`: ISO 4217 currency (e.g., `USD`, `TWD`)
- `method`: Submission or auth method (e.g., `google`, `email`)
- `search_term`: User search text

## Notes

- If you need ecommerce tracking, prefer GA4's `items` array and standard ecommerce params.
- Keep parameter keys consistent across pages to simplify reporting.
- When you only have a label, set `event_label` and optionally add `link_text`.
