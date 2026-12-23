# Enquiry verification

The existing enquiry email continues to arrive first with status New. When the
spam check passes, Turnstile succeeds and the existing Brevo and KV bindings
are available, the Worker attempts to send a confirmation link to the visitor.
The visitor must press Confirm on the landing page. The link expires after
24 hours. A successful confirmation updates the KV record to Verified and
emails the owner a short notification.

Verified means mailbox access only. Check the business relationship and goal
yourself before marking a lead Qualified. Mark suspicious leads Spam in your
lead sheet. Flagged, blocked, internal test and unverified-human submissions do
not receive confirmation emails. Owner delivery remains available for manual
review if verification is unavailable.

## Owner checklist

1. Confirm the Worker has CONTACT_KV, TURNSTILE_SECRET, BREVO_API_KEY and
   VERIFY_FROM configured. The existing contact flow uses these bindings.
   Check the enquiry form has the Turnstile site key and email delivery works.
2. Deploy from the merged branch only after reviewing the PR. Test on staging
   with a real mailbox and the corresponding allowed Turnstile hostname.
3. Look for lead: keys in the bound KV namespace. Each stores the reference,
   status, contact details and source hints. New records expire after seven
   days; verified records after 180 days. Change the lead sheet status after
   checking the business. Verification records can also be reviewed in KV.
4. Check the original enquiry email for landing page, referrer and UTM fields.
   These are visitor-supplied hints. An absent referrer means direct or unknown;
   a UTM term is a campaign label and cannot prove an organic Google keyword.

## Limits

KV is eventually consistent. Cooldowns, daily counters and single-use checks
are best effort across locations. A recently opened link may need a retry.
Use a Durable Object or transactional database if strict single-use or hard
global limits are required. The email cooldown is 15 minutes and the daily
target is 100 verification emails. Monitor Brevo usage and set provider-side
limits. If sending fails, the original owner email remains available.

Avoid logging confirmation URLs or tokens. Review privacy disclosures and
retention settings before enabling the feature in production. Roll back by
reverting this PR. Existing lead records expire under their configured TTLs.
