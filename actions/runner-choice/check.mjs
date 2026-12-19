// Every job of a repository's workflows runs on our runners only for trusted code, and on GitHub-hosted runners
// otherwise (README.md, "Runner choice"). Each job's runs-on is evaluated with GitHub's own expression library
// against untrusted events (a fork's pull request, a comment, an event this check does not know); any that names
// a self-hosted label or a runner group fails.
//
//   node check.mjs [ROOT]          check ROOT/.github/workflows (ROOT defaults to the working directory)
//   node check.mjs --explain ROOT  also print where each job runs for the event in GITHUB_EVENT_PATH
import { readFileSync, readdirSync, existsSync } from "node:fs";
import { join } from "node:path";
import { parse } from "yaml";
import { Lexer, Parser, Evaluator, data } from "@actions/expressions";

// The one expression a job that uses our runners carries; LABELS is its runner set as a JSON array.
export const TRUSTED =
  "(contains(fromJSON('[\"push\",\"schedule\",\"workflow_dispatch\",\"merge_group\"]'), github.event_name) || " +
  "(startsWith(github.event_name, 'pull_request') && github.event.pull_request.head.repo.full_name == github.repository))";
export const runsOn = (labels) => `\${{ ${TRUSTED} && fromJSON('${JSON.stringify(labels)}') || 'ubuntu-latest' }}`;

// Older shared workflows put every event on our runners.
const UNGATED_SHARED = /^lumilang\/\.github\/\.github\/workflows\/[^@]+@(v1|v1\.0\.0)$/;
const REPOSITORY = "lumilang/example";

const fork = { full_name: "someone/example" };
export const UNTRUSTED = {
  "a fork's pull request": { event_name: "pull_request", event: { pull_request: { head: { repo: fork } } } },
  "a pull request whose fork was deleted": { event_name: "pull_request", event: { pull_request: { head: { repo: null } } } },
  "a fork's pull_request_target": { event_name: "pull_request_target", event: { pull_request: { head: { repo: fork } } } },
  "a review on a fork's pull request": { event_name: "pull_request_review", event: { pull_request: { head: { repo: fork } } } },
  "a comment on a pull request": { event_name: "issue_comment", event: { issue: { pull_request: {} } } },
  "a workflow_run after a fork's run": { event_name: "workflow_run", event: { workflow_run: { head_repository: fork } } },
  "an event this check does not know": { event_name: "some_future_event", event: {} },
};
const same = { full_name: REPOSITORY };
export const TRUSTED_EVENTS = {
  push: { event_name: "push", event: {} },
  schedule: { event_name: "schedule", event: {} },
  workflow_dispatch: { event_name: "workflow_dispatch", event: {} },
  merge_group: { event_name: "merge_group", event: {} },
  "a pull request from a branch of this repository": { event_name: "pull_request", event: { pull_request: { head: { repo: same } } } },
};

const EXPRESSION = /^\$\{\{([\s\S]*)\}\}$/;

// Evaluate one runs-on value; returns the runner labels it asks for, as an array of strings.
export function evaluate(value, github, extra = {}) {
  if (typeof value !== "string") return labelsOf(value);
  const match = value.trim().match(EXPRESSION);
  if (!match) {
    if (value.includes("${{")) throw new Error("runs-on mixes text and an expression; write one expression");
    return [value];
  }
  const contexts = { github: { repository: REPOSITORY, ...github }, inputs: {}, needs: {}, matrix: {}, strategy: {}, vars: {}, ...extra };
  const lexed = new Lexer(match[1]).lex();
  const expression = new Parser(lexed.tokens, Object.keys(contexts), []).parse();
  const result = new Evaluator(expression, JSON.parse(JSON.stringify(contexts), data.reviver)).evaluate();
  return labelsOf(JSON.parse(JSON.stringify(result, data.replacer)));
}

function labelsOf(value) {
  if (value === null || value === undefined) return [];
  if (Array.isArray(value)) return value.map(String);
  if (typeof value === "object") return ["group:" + (value.group ?? ""), ...labelsOf(value.labels)];
  return [String(value)];
}

const ours = (labels) => labels.some((label) => label === "self-hosted" || label.startsWith("group:"));

function inputDefaults(workflow) {
  const on = workflow.on ?? workflow[true];
  const inputs = (on && typeof on === "object" && on.workflow_call?.inputs) || {};
  return Object.fromEntries(Object.entries(inputs).map(([name, spec]) => [name, spec?.default ?? null]));
}

export function checkWorkflow(file, text) {
  const problems = [];
  const workflow = parse(text, { maxAliasCount: 1000 }) ?? {};
  const inputs = inputDefaults(workflow);
  for (const [name, job] of Object.entries(workflow.jobs ?? {})) {
    if (typeof job?.uses === "string" && UNGATED_SHARED.test(job.uses)) {
      problems.push(`${file}: job ${name}: ${job.uses} puts every event on our runners; pin v1.1.0 or later`);
    }
    if (job?.["runs-on"] === undefined) continue;
    for (const [event, github] of Object.entries(UNTRUSTED)) {
      let labels;
      try {
        labels = evaluate(job["runs-on"], github, { inputs });
      } catch (error) {
        problems.push(`${file}: job ${name}: runs-on cannot be evaluated (${error.message})`);
        break;
      }
      if (ours(labels)) {
        problems.push(`${file}: job ${name}: runs on our runners for ${event} (${JSON.stringify(labels)}); use the runner choice expression`);
        break;
      }
    }
  }
  return problems;
}

export function workflowFiles(root) {
  const directory = join(root, ".github", "workflows");
  if (!existsSync(directory)) return [];
  return readdirSync(directory).filter((file) => /\.ya?ml$/.test(file)).sort().map((file) => join(directory, file));
}

function explain(files) {
  const path = process.env.GITHUB_EVENT_PATH;
  if (!path || !existsSync(path)) return;
  const github = { event_name: process.env.GITHUB_EVENT_NAME, repository: process.env.GITHUB_REPOSITORY, event: JSON.parse(readFileSync(path, "utf8")) };
  console.log(`For this run (${github.event_name}, head ${github.event.pull_request?.head?.repo?.full_name ?? "-"}):`);
  for (const file of files) {
    const workflow = parse(readFileSync(file, "utf8"), { maxAliasCount: 1000 }) ?? {};
    for (const [name, job] of Object.entries(workflow.jobs ?? {})) {
      if (job?.["runs-on"] === undefined) continue;
      try {
        console.log(`  ${file}: ${name}: ${JSON.stringify(evaluate(job["runs-on"], github, { inputs: inputDefaults(workflow) }))}`);
      } catch (error) {
        console.log(`  ${file}: ${name}: depends on this run (${error.message})`);
      }
    }
  }
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const args = process.argv.slice(2);
  const wantExplain = args[0] === "--explain";
  const root = (wantExplain ? args[1] : args[0]) ?? ".";
  const files = workflowFiles(root);
  if (files.length === 0) {
    console.error(`runner choice: no workflows under ${root}/.github/workflows`);
    process.exit(1);
  }
  const problems = files.flatMap((file) => checkWorkflow(file, readFileSync(file, "utf8")));
  if (wantExplain) explain(files);
  for (const problem of problems) console.log(`::error::${problem}`);
  console.log(`runner choice: ${files.length} workflows, ${problems.length} problems`);
  process.exit(problems.length ? 1 : 0);
}
