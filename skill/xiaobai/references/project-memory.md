# Project Memory System

Use this to create a durable project memory that every agent reads and updates.

## Required Files

For any concrete project, create these files before implementation begins. If they already exist, read and update them instead of overwriting them.

```txt
docs/PROJECT_MANUAL.md
docs/agents/commander/AGENT_REPORT.md
docs/agents/ui-design/AGENT_REPORT.md
docs/agents/frontend/AGENT_REPORT.md
docs/agents/backend/AGENT_REPORT.md
docs/agents/deploy/AGENT_REPORT.md
docs/agents/ops/AGENT_REPORT.md
```

Use templates from:

```txt
assets/templates/PROJECT_MANUAL.md
assets/templates/agents/*/AGENT_REPORT.md
```

## PROJECT_MANUAL Purpose

`PROJECT_MANUAL.md` is the project constitution and shared memory. It should contain:

- Product goal.
- User command summaries.
- Current architecture.
- Current stage.
- Fixed agent roles.
- Frontend decisions.
- Backend decisions.
- API contract.
- Database/cache/queue/file decisions.
- Deployment/ops decisions.
- Cost and paid-service choices.
- Secrets index.
- Agent handoff notes.
- Commander decisions.

It should be concise enough to read, but detailed enough to keep agents aligned.

## User Command Summary Rule

When the user gives a command:

- Do not paste it verbatim unless exact wording is needed.
- Summarize intent in clear structured language.
- Extract decisions, constraints, and open questions.
- Note date/time if useful.

Example:

```md
### 2026-06-19 User Requirement Summary
- User wants a multi-user AI content platform.
- Required sides: homepage, user workspace, admin console.
- Required capabilities: registration/login, text rewriting, image generation, video generation.
- User prefers beginner-friendly explanations and cost-aware architecture.
- CDN should be optional because it may create traffic cost.
```

## Secrets and Sensitive Information

Never store plaintext:

- API keys.
- Access tokens.
- Refresh tokens.
- Passwords.
- SSH private keys.
- Server account passwords.
- Database URLs with credentials.
- Cloud provider secrets.

Store only:

```md
## Sensitive Information Index

| Name | Purpose | Store In | Used By | Status |
|---|---|---|---|---|
| AI_API_KEY | AI text/image/video generation | .env.local / deployment env vars | Backend Agent | User provided; value not stored |
| SERVER_SSH_HOST | Deployment target host | local secret manager / deploy env | Deploy Agent | User provided; value not stored |
```

If a secret appears in chat or files:

1. Do not repeat it.
2. Add safe index entry.
3. Recommend rotation if it was exposed.

## Memory Update Rules

Update `PROJECT_MANUAL.md` when:

- Architecture changes.
- API contract changes.
- Database schema changes.
- Queue/task model changes.
- User changes scope.
- Paid infrastructure is approved/rejected.
- Secret index changes.
- Deployment or ops strategy changes.
- Commander issues a new stage/assignment.

Update role report when:

- The role starts a task.
- The role completes a task.
- The role discovers a blocker.
- The role changes contracts that affect others.

## Report Detail Level

Role reports must be detailed enough for the Commander to verify:

- What was read.
- What was changed.
- Why it was changed.
- How it was verified.
- What other agents need to do next.

Avoid vague reports:

- Bad: "Finished frontend."
- Good: "Created user task progress page using mock `taskId`, added API client placeholders for `POST /api/tasks` and `GET /api/tasks/:id`, verified route works in dev preview."

## Manual Drift Prevention

If code and manual disagree:

1. Commander checks evidence.
2. Commander decides whether code or manual is the source of truth.
3. Update the other side immediately.
4. Record the decision.

## Existing Project Handling

If `docs/PROJECT_MANUAL.md` already exists:

- Read it first.
- Do not overwrite it.
- Append a new decision/update section.
- Preserve useful historical entries.

If role report exists:

- Append a new dated section.
- Do not delete previous reports.
