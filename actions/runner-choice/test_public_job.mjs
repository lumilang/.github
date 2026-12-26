// public-job.yml sends the owner's own builds to the public pool and every other run to GitHub's runners.
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { parse } from "yaml";
import { evaluate } from "./check.mjs";

const workflow = parse(readFileSync(new URL("../../.github/workflows/public-job.yml", import.meta.url), "utf8"));
const runsOn = workflow.jobs.job["runs-on"];
assert.ok(!runsOn.includes("inputs."), "an input chooses the runner");

const owner = { actor_id: "7721625", actor: "thomasnordquist", triggering_actor: "thomasnordquist" };
const from = (name) => ({ event: { pull_request: { head: { repo: name && { full_name: name } } } } });
const pool = ["self-hosted", "public-pool"];
const where = (changed) => evaluate(runsOn, { ...owner, event: {}, ...changed });

for (const event_name of ["push", "schedule", "workflow_dispatch"]) assert.deepEqual(where({ event_name }), pool, event_name);
assert.deepEqual(where({ event_name: "pull_request", ...from("lumilang/example") }), pool, "own pull request");

const stranger = { actor_id: "1", actor: "stranger" };
const hosted = {
  "a fork's pull request": { event_name: "pull_request", ...from("stranger/example"), ...stranger, triggering_actor: "stranger" },
  "a fork's run the owner re-ran or approved": { event_name: "pull_request", ...from("stranger/example"), ...stranger },
  "the owner's push to a fork's branch": { event_name: "pull_request", ...from("stranger/example") },
  "a deleted fork": { event_name: "pull_request", ...from(null) },
  "a collaborator": { event_name: "push", actor_id: "2", actor: "collaborator", triggering_actor: "collaborator" },
  "the owner's run another re-ran": { event_name: "push", triggering_actor: "collaborator" },
  "Dependabot": { event_name: "pull_request", ...from("lumilang/example"), actor_id: "49699333", actor: "dependabot[bot]",
    triggering_actor: "dependabot[bot]" },
  "the owner's name on another account": { event_name: "push", actor_id: "1" },
};
for (const event_name of ["pull_request_target", "workflow_run", "issue_comment", "issues", "merge_group", "new_event"]) {
  hosted[event_name] = { event_name, ...from("lumilang/example") };
}
for (const [row, changed] of Object.entries(hosted)) assert.deepEqual(where(changed), ["ubuntu-latest"], row);
console.log("public job: every row runs where it must");
