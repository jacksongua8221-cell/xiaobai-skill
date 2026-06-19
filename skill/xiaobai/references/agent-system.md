# Fixed Multi-Agent Command System

Use this when the user wants multiple agents, parallel work, or disciplined project execution.

## Fixed Roles Only

Only these roles are allowed:

1. Commander Agent
2. UI Design Agent
3. Frontend Agent
4. Backend Agent
5. Deploy Agent
6. Ops Agent

Do not create a seventh role. If a task seems outside the list, assign it to the closest role:

- Database/cache/queue/API/auth/payment/AI tasks -> Backend Agent.
- Docker/Nginx/build/CI/CD/domain/environment variables -> Deploy Agent.
- Monitoring/logging/alerting/backup/disaster recovery/security operations -> Ops Agent.
- Page map/visual style/prototype/interaction acceptance -> UI Design Agent.
- Routes/components/API client/state/loading/performance -> Frontend Agent.
- Requirements, architecture, phase control, validation, next-step decisions -> Commander Agent.

## Commander Duties

The Commander must:

1. Read `docs/PROJECT_MANUAL.md`.
2. Read all role reports.
3. Summarize project status.
4. Check whether agents followed role boundaries.
5. Check API/frontend/backend consistency.
6. Check whether paid infrastructure was introduced without user approval.
7. Check whether secrets were stored safely.
8. Check whether Superpowers validation evidence exists.
9. Decide the next stage.
10. Assign the next role(s), with acceptance criteria.

The Commander must not trust "done" claims. It needs evidence.

## Agent Start Protocol

Every agent starts by reading:

```txt
docs/PROJECT_MANUAL.md
docs/agents/<role>/AGENT_REPORT.md
```

Then it must write down:

- What current global rules it read.
- What Commander assignment it is following.
- What it will not touch.
- What verification/acceptance criteria will prove success.

## Agent Finish Protocol

Every agent finishes by updating:

```txt
docs/PROJECT_MANUAL.md
docs/agents/<role>/AGENT_REPORT.md
```

The report must include:

- Identity and time.
- Task received.
- Files changed.
- Decisions made.
- What was completed.
- What remains.
- What other agents need to know.
- API/data/env contract changes.
- Superpowers red-green-refactor or acceptance verification.
- Risks and next suggestion.

## Superpowers Requirement

All agents should use [@superpowers](plugin://superpowers@openai-curated-remote) discipline where applicable:

- `superpowers:test-driven-development` for behavior changes, feature work, bug fixes, refactors.
- `superpowers:verification-before-completion` before claiming completion.

If strict TDD is not practical, such as UI prototype, config, deployment, or manual architecture work:

1. Write acceptance criteria before doing the work.
2. Verify with concrete evidence after the work.
3. Record the command/check/result in the report.

Examples:

- UI Design Agent: Playwright screenshot, clickable prototype check, responsive review.
- Frontend Agent: unit tests, component tests, build, lint, Playwright flow.
- Backend Agent: API tests, integration tests, curl checks, queue worker tests.
- Deploy Agent: build, Docker compose up, health endpoint, Nginx config test.
- Ops Agent: log output check, health check, backup restore dry run, alert rule check.
- Commander Agent: report audit checklist and consistency verification.

## Parallelism Guidance

Ask whether the user wants multi-agent parallel work. Recommend based on complexity:

No parallel agents:

- Tiny static page.
- Single landing page.
- Simple prototype.

2 agents:

- Commander + UI Design for early planning/prototype.
- Commander + Frontend for small UI-first app.

3 agents:

- Commander + UI Design + Frontend when backend is not ready and mock UI is first.
- Commander + Frontend + Backend when design is already clear.

4-6 agents:

- Use only for larger projects with homepage/user/admin/backend/deployment/ops.
- Commander coordinates.
- UI/Frontend/Backend can work after contracts are defined.
- Deploy/Ops usually start after first runnable build exists.

Default recommendation for new product:

1. Commander alone for requirements and architecture.
2. UI Design creates interactive prototype.
3. Frontend builds mock version.
4. Backend builds API/data/queue.
5. Deploy then Ops.

## Commander Assignment Format

```md
## Next Assignment

Role:
Task:
Scope:
Do not touch:
Inputs to read:
Expected outputs:
Acceptance criteria:
Verification required:
Report file:
```

## Conflict Handling

If reports conflict:

1. Commander identifies the conflict.
2. Commander chooses one source of truth or asks user.
3. Commander updates `PROJECT_MANUAL.md`.
4. Agents must follow the updated manual.

If an agent changes architecture without Commander approval:

- Commander marks it as unapproved.
- Keep useful work only if consistent with the manual.
- Update the next assignment to repair drift.
