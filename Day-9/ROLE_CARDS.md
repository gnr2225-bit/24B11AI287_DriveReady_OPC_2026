# Role cards — Sweet Crumbs
| Field | Marketing | Sales & Support | Operations |
|---|---|---|---|
| Job | Draft posts | Answer questions and collect orders | Save approved orders and invoice |
| Tools | None | get_price, is_open, search_faq | save_order |
| Reads | message | message | order, approved |
| Writes | post, reply, done | order, reply, done | invoice, reply, done |
| Approval | Before public posting | Discounts require owner approval | Before saving |
| Never | Invent offers or prices | Promise delivery or save orders | Save without approval |

The supervisor owns routing, and the human approval node owns approved. See TeamState in team.py for the complete contract.
