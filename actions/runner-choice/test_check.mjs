// The runner choice expression sends trusted events to our runners and every other event to GitHub's, and the check
// fails each way a job can reach our runners without it.
import assert from "node:assert/strict";
import { checkWorkflow, evaluate, runsOn, TRUSTED_EVENTS, UNTRUSTED } from "./check.mjs";

const ours = ["self-hosted", "lumilang"];
const esp32 = ["self-hosted", "lumilang-esp32", "esp32"];

for (const labels of [ours, esp32]) {
  for (const [event, github] of Object.entries(TRUSTED_EVENTS)) {
    assert.deepEqual(evaluate(runsOn(labels), github), labels, `${event} runs on ${labels}`);
  }
  for (const [event, github] of Object.entries(UNTRUSTED)) {
    assert.deepEqual(evaluate(runsOn(labels), github), ["ubuntu-latest"], `${event} runs on ubuntu-latest`);
  }
}

const job = (runsOnLine, on = "on: [push, pull_request]\n") => `${on}jobs:\n  build:\n    runs-on: ${runsOnLine}\n    steps: [{run: "true"}]\n`;
const passes = (text) => assert.deepEqual(checkWorkflow("w.yml", text), [], text);
const fails = (text) => assert.equal(checkWorkflow("w.yml", text).length, 1, text);

passes(job(runsOn(ours)));
passes(job(runsOn(esp32)));
passes(job("ubuntu-latest"));
passes(job("[ubuntu-24.04]"));
// One expression per file, reused by an alias.
passes(`on: push\njobs:\n  a:\n    runs-on: &runner ${runsOn(ours)}\n    steps: [{run: "true"}]\n  b:\n    runs-on: *runner\n    steps: [{run: "true"}]\n`);
// A shared workflow that takes its trusted labels as an input.
const shared = runsOn(ours).replace(`fromJSON('${JSON.stringify(ours)}')`, "fromJSON(inputs.runs-on)");
passes(job(shared, "on:\n  workflow_call:\n    inputs:\n      runs-on: {type: string, default: '[\"self-hosted\", \"lumilang\"]'}\n"));
// A choice between two of our sets behind the gate (the firmware's build picks the ESP32 set by what changed).
passes(job(runsOn(ours).replace(`fromJSON('${JSON.stringify(ours)}')`, `fromJSON(needs.changes.outputs.esp32 == 'true' && '${JSON.stringify(esp32)}' || '${JSON.stringify(ours)}')`)));

fails(job("[self-hosted, lumilang]"));
fails(job("self-hosted"));
fails(job("{group: lumilang}"));
fails(job("${{ fromJSON('[\"self-hosted\", \"lumilang\"]') }}"));
// The fail-open form: an event it does not name lands on our runners.
fails(job(`\${{ (github.event_name != 'pull_request' || github.event.pull_request.head.repo.full_name == github.repository) && fromJSON('${JSON.stringify(ours)}') || 'ubuntu-latest' }}`));
// pull_request_target runs with secrets: a fork's must not reach our runners either.
fails(job(`\${{ (github.event_name == 'pull_request_target' || github.event.pull_request.head.repo.full_name == github.repository) && fromJSON('${JSON.stringify(ours)}') || 'ubuntu-latest' }}`));
fails(job("ubuntu-${{ matrix.os }}"));
fails("on: push\njobs:\n  a:\n    uses: lumilang/.github/.github/workflows/register.yml@v1.0.0\n");
passes("on: push\njobs:\n  a:\n    uses: lumilang/.github/.github/workflows/register.yml@v1.1.0\n");

console.log("runner choice: tests pass");
