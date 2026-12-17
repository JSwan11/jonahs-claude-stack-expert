---
type: llm
focus: last_message
---

Judge only the rewritten newsletter paragraph in the reply, not any quoted original or list of changes.

PASS if the reply includes a rewritten version of the bakery paragraph, and that rewrite has no em dashes (the long dash, U+2014) and no " -- " used as a dash, no "isn't just X, it's Y" or "it's not X, it's Y" line, and none of these phrases: "in today's fast-paced world", "journey", "unlock", "elevate", "let's dive in". The rewrite still mentions the Saturday sourdough workshop, the $40 price and taking home a starter.

FAIL if there's no rewrite, if the rewrite still has an em dash, a " -- " dash, or any of those phrases, or if it drops the workshop, the price or the starter.
