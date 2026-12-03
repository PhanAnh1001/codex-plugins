---
name: jira-workflow
description: Keep Jira in step with the development work using an explicitly connected supported Jira tool, driven by the [jira] section of .claude/dev-workflow.toml — search for an existing issue before creating one, create issues under the configured epic/label structure with a description in the configured language and sections, estimate as (AI research + AI coding/testing + human reading/deciding, minimum) × estimate_factor with the breakdown in the description, and on Done log the real time spent and set remaining to 0. Always dry-runs and shows the list before bulk changes; never prints a PAT. Use for any Jira action tied to dev work, including from session-closeout. Triggers on "jira", "tạo task", "tạo issue", "log work", "log giờ", "đóng task", "chuyển Done", "estimate", "ước lượng", "cập nhật jira", "update jira theo kết quả", "log work hôm nay", "cập nhật jira rồi log work", "báo cáo tuần", "weekly report". No Jira tool is bundled with this Codex port.
---

<!-- Bản port tự động từ claude-plugins: dev-workflow/plugins/dev-workflow/skills/jira-workflow/SKILL.md. Phần chung sửa ở nguồn đó; chỉ sửa ở đây phần riêng cho Codex. -->

Before running helpers, resolve `DEV_WORKFLOW_ROOT` to the plugin root: two directories above this skill directory (the directory containing `skills/`, `scripts/`, and `templates/`). Use that absolute path in commands; it is a shell variable you set, not a Codex-provided environment variable. Load sibling skills by reading `../<name>/SKILL.md` relative to this skill directory; `$<name>` denotes skill invocation when available.


# jira-workflow

## Summary

- **Purpose:** apply one consistent set of Jira rules in every repo, parameterised by `[jira]` in
  `.codex/dev-workflow.toml` (legacy `.claude/dev-workflow.toml` also supported), so the user stops correcting estimates, structure and language by hand.
- **Tool availability:** Jira is unavailable in this package. Discover an explicitly connected supported Jira tool first. If none is available, report the missing dependency and stop Jira actions; continue independent local work. Never assume `jira-tools`, `jira-cli`, a PAT, or a REST endpoint is installed. Use the connected tool’s documented schema and authentication; do not extract secrets.
- **Config keys:** `jira.project`, `jira.estimate_factor`, `jira.language`,
  `jira.description_sections`, `jira.guide` (repo doc describing epics, labels, issue types).
- **Safety:** read-only commands freely; every write is shown first (`--dry-run`), and bulk writes (more
  than one issue) need the user's confirmation of the list. Secrets never appear in output.
- **Missing config:** without `jira.project`, ask which project to use; never guess a project, epic or
  label. Offer to add a `[jira]` section from the example config.

## 1. Before any write

### 1.1 Context

1. Read config with `"${DEV_WORKFLOW_ROOT}/scripts/dw" config --get jira --json` (defaults:
   `${DEV_WORKFLOW_ROOT}/skills/dev-triage/references/config-defaults.md`).
2. Read `jira.guide` if set: it decides epics, labels, issue types and any project-specific rule. Project
   rules there win over the defaults in this skill.
3. Confirm the connected tool supports the requested read/write operations. Missing capability: stop that action and report it.
4. Inspect the tool’s field/type metadata before constructing a payload.

### 1.2 What belongs in Jira

Jira tracks the product work. Tooling work on the agent setup itself does not become an issue unless the
user asks. A defect gets the issue type for bugs, not a task with a "bug" label.

## 2. Find or create

### 2.1 Search first

Search before creating, by keywords from the work and by requirement/plan IDs:

Use the connected tool to search the configured project by work keywords and requirement/plan IDs, ordered by recent updates.

An open issue that matches the work: reuse it (update/comment) instead of creating a duplicate. Several
plausible matches: list them and ask.

### 2.2 Create

- Structure from `jira.guide`: epic link/parent, labels, issue type. Exactly the labels the guide
  requires — no extra ad-hoc labels.
- Leave the assignee empty unless the user named a person in this request.
- Title and body in `jira.language`, with full diacritics where the language has them; identifiers,
  commands and paths verbatim.
- Description body: one heading per entry of `jira.description_sections`, in that order.
- Formatting: Jira Server renders **wiki markup, not Markdown** — use `h3.`, `*bold*`, `{{code}}`, `*`
  bullets. Markdown arrives as raw characters.
- Epics/parent issues carry no estimate.

Prepare the complete issue payload and show it before writing. Use the connected tool’s preview/dry-run when supported; otherwise show a local draft. Execute only within the user’s authorization.

## 3. Estimate

### 3.1 Formula

`estimate = (AI research + AI coding/testing + human reading/deciding) × jira.estimate_factor`

- Each component is the **minimum** realistic time for agent-driven work, not the time a person would
  take to type it. Only machine-bound work (long runs, real data re-processing) stays large.
- Round **up** to the next half hour.
- Write the breakdown (three components, factor, result) into the description's details section so the
  number can be audited. Keep the method out of the summary line.

### 3.2 Example

Research 0.5h + coding/testing 1.5h + human review 0.5h = 2.5h × 1.1 = 2.75h → **3h**.

## 4. Progress and Done

### 4.1 Progress

Use the connected tool to comment results (changes, gate result, relative plan/report links, open items) and inspect available transitions before selecting the real status.

### 4.2 Done

Only when the gate is green and the issue scope is finished, measure real active time from authorized session history if available (gaps over 30 minutes count as idle), plus user-reported review time. Report the method. Prepare a dated worklog, remaining estimate 0, transition and summary comment using supported operations. Read back results. If any operation is unsupported, report the exact values for manual entry; never improvise a REST call or blindly retry an uncertain write.

## 5. Bulk changes

Creating, updating or closing more than one issue:

1. Build the full list (key or "new", action, title, estimate or worklog time).
2. Preview each operation using supported tool capabilities or a local draft and show the list as a table.
3. Wait for the user's confirmation, then execute, and report each result (key + URL or error).
4. Report each failure and stop retries on authentication/configuration errors. Re-read transition metadata if the selected status is unavailable.

## 6. Weekly report

1. Query issues updated during the last seven days in the configured project, using supported search/pagination.
2. Group by status: done this week, in progress, blocked/waiting (labels from `jira.guide`), new.
3. For each done issue: key, title, estimate vs logged time when available.
4. Write the report in `jira.language`, summary first (counts, key outcomes, blockers), then the groups.
   Do not write it into Jira unless the user asks.

## 7. Output hygiene

- Never print, echo or paste the PAT, keychain contents or `secrets` files; never pass a token on the
  command line.
- Pass description/comment text as structured tool arguments; do not save Jira drafts in the repo.
- In the final report list each issue touched: key, action, result.
