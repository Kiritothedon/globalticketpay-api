#!/usr/bin/env node
/**
 * Minimal GlobalTicketPay API lookup example (Node 18 or newer).
 *
 * Usage:
 *   GTP_API_KEY=gtp_live_xxx node examples/lookup.js 12345678 TX bexar,shavano
 *   GTP_API_KEY=gtp_live_xxx node examples/lookup.js 060027360 GA atlanta,fultongastatecourttraffic
 *   GTP_API_KEY=gtp_live_xxx node examples/lookup.js 12345678 TX all
 *
 * Args:
 *   1) driver license  2) state (2 letters, currently TX or GA)  3) comma separated jurisdiction ids, or "all"
 */
const BASE_URL = process.env.GTP_BASE_URL || "https://www.globalticketpay.com/api/v1";

async function main() {
  const apiKey = process.env.GTP_API_KEY;
  if (!apiKey) {
    console.error("Set GTP_API_KEY in your environment.");
    process.exit(1);
  }

  const [, , dl = "12345678", state = "TX", juris = "bexar,shavano"] = process.argv;
  const jurisdictions = juris === "all" ? "all" : juris.split(",").map((s) => s.trim());

  const res = await fetch(`${BASE_URL}/lookup`, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${apiKey}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ jurisdictions, driver_license: dl, state }),
  });

  const body = await res.json();
  if (!body.ok) {
    console.error(`Error ${res.status} ${body.error.code}: ${body.error.message}`);
    process.exit(1);
  }

  const { summary, results } = body.data;
  console.log(`Found ${summary.total_tickets} ticket(s) across ${summary.jurisdictions_searched} jurisdiction(s).`);
  for (const j of results) {
    if (j.ticket_count === 0) continue;
    console.log(`\n${j.jurisdiction_name} (${j.ticket_count}):`);
    for (const t of j.tickets) {
      console.log(`  - ${t.citation_number || "n/a"} | ${t.violation || "n/a"} | $${t.fine_amount ?? "?"} | due ${t.due_date || "n/a"}`);
    }
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
