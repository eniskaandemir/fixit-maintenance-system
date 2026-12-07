# FixIt — Project Record (Labs 01–03)

## Lab 01 — Team and product goal

### Problem
Apartment maintenance requests are often reported through calls, messages, or email. Requests can be forgotten, residents may not know their current status, and property managers may lack one clear place to organize work.

### Product goal
FixIt will provide apartment residents with a simple way to report maintenance problems and track their resolution, while allowing property management to review, prioritize, and process those requests.

### Target users
**Resident**
- Report a maintenance issue
- View submitted requests
- Check current status

**Property Manager**
- View incoming requests
- Review details
- Update status and priority
- Organize unresolved work

### Candidate user journeys

#### Journey 1 — Report a problem
1. Resident signs in.
2. Resident opens Create Request.
3. Resident enters title, description, and category.
4. Resident submits the request.
5. System creates it with status **New**.

#### Journey 2 — Process a request
1. Property manager signs in.
2. Manager opens the request list.
3. Manager opens a request.
4. Manager updates the request status.
5. The new status becomes visible to the resident.

#### Journey 3 — Check progress
1. Resident signs in.
2. Resident opens My Requests.
3. Resident selects a request.
4. System shows the request details and current status.

### Assumptions
- Users have a modern web browser and internet access.
- Residents enter maintenance problems manually.
- The first version targets one small residential property.
- Property management checks new requests regularly.
- The semester data set is small.

### Glossary
- **Resident:** apartment occupant who reports and tracks a maintenance problem.
- **Property Manager:** authorized user who reviews and manages maintenance requests.
- **Maintenance Request:** one reported maintenance problem stored by FixIt.
- **Category:** type of maintenance problem, such as Plumbing or Electrical.
- **Priority:** operational urgency assigned to a request.
- **Status:** current workflow state of a request.
- **Sprint:** one implementation iteration with a goal, review, and retrospective.
- **Definition of Done:** agreed conditions that must be satisfied before work is considered complete.
- **CI:** Continuous Integration; automated checks that run when code changes are pushed or proposed.

### Risks
- **Product:** users may prefer phone/messages. Mitigation: keep reporting fast and simple.
- **Technical:** role permissions may be implemented incorrectly. Mitigation: define and test authorization early.
- **Data:** one resident could access another resident's request. Mitigation: enforce ownership/role checks.
- **Scope:** too many optional features may be added. Mitigation: protect the MVP and keep an explicit out-of-scope list.
- **Process:** this project is currently individual despite the course's normal team model. Mitigation: keep work traceable and document the deviation honestly.

### Out of scope
- Payments and rent management
- Native mobile application
- AI fault diagnosis
- IoT/smart-home integration
- Real-time chat
- External maintenance-company integration
- Automatic technician scheduling
- Complex enterprise analytics

### Working agreement (individual adaptation)
- All planned work is recorded as GitHub issues.
- Important decisions are recorded in documentation, issues, or PRs.
- Work is developed on feature branches where appropriate.
- A task is not marked Done until acceptance criteria and tests are satisfied.
- Blockers are recorded instead of being hidden.
- Peer review is not claimed unless a real second reviewer participates.

---

## Lab 02 — Backlog and requirements

### Prioritized backlog
1. **US-01 Authentication:** As a resident, I want to sign in so that I can access my requests securely.
2. **US-02 Create request:** As a resident, I want to create a maintenance request so that I can report a problem.
3. **US-03 My requests:** As a resident, I want to view my requests so that I can track reported problems.
4. **US-04 Manager request list:** As a property manager, I want to view submitted requests so that I can manage maintenance work.
5. **US-05 Update status:** As a property manager, I want to update request status so that progress is visible.
6. **US-06 Priority:** As a property manager, I want to set priority so urgent work is handled first.
7. **US-07 Request details:** As a user, I want to view request details.
8. **US-08 Edit request:** As a resident, I want to correct a newly created request.
9. **US-09 Cancel request:** As a resident, I want to cancel an unresolved request.
10. **US-10 Filter requests:** As a property manager, I want to filter requests.

### Prioritization rationale
Items are ordered by user value, dependency, risk, and demonstrability. The first vertical slice is: resident identifies themselves → submits a request → manager can see it.

### Acceptance criteria

#### US-02 — Create maintenance request
- Signed-in resident can open the request form.
- Title, description, and category are required.
- A valid submission creates one request.
- New requests start with status **New**.
- Created request appears in the resident's list.
- Missing required fields are rejected.

Example:
**Given** a signed-in resident  
**When** they submit a plumbing problem with all required fields  
**Then** the system creates a request with status **New**.

#### US-03 — View my requests
- Resident can see their own requests.
- Each item shows at least title, category, status, and creation date.
- Resident cannot see another resident's private requests.
- Selecting a request opens its details.

#### US-04 — Manager views requests
- Property manager can access the submitted-request list.
- Newly created requests appear in the list.
- Manager can open request details.
- Resident cannot access manager-only pages.

#### US-05 — Update request status
Allowed statuses: **New, Assigned, In Progress, Resolved**.
- Only authorized management role can change status.
- Valid status is stored and visible to the resident.
- Invalid status values are rejected.

### Quality constraints
**Security**
- Passwords must not be stored as plain text.
- Private functions require authentication.
- Residents cannot modify another resident's requests.
- Secrets are not committed to Git.

**Usability**
- Basic request submission should require only essential information.
- Required fields and validation errors must be clear.

**Performance**
- For the expected semester-scale data set, normal pages should respond within about two seconds under normal local/test conditions.

**Data integrity**
Every request must have a unique ID, owner, title, description, category, valid status, and creation timestamp.

**Maintainability**
Business logic should be separated into understandable modules and important behavior should have automated tests.

### Measurable quality scenarios

1. **Performance scenario**  
   Given the semester-scale test data set, when a user opens a normal application page, the server response should complete within **2 seconds** under normal local/test conditions.

2. **Authorization scenario**  
   Given a resident is signed in, when they attempt to access or modify a maintenance request owned by another resident, the system must deny the operation in **100% of automated authorization tests**.

3. **Data-validity scenario**  
   Given a maintenance request submission is missing any required field (title, description, or category), the system must reject the submission in **100% of automated validation tests**.

### Oversized story split
The large story “As a property manager, I want to manage maintenance requests” is split into:
- View requests
- Open request details
- Update status
- Set priority
- Assign request
- Filter requests

---

## Lab 03 — Sprint 0 and workflow

### Method choice
**Scrum with selected XP practices**.

Scrum fits because the course requires Sprint 0 and three iterations, the product can be delivered in small vertical slices, and feedback can change priorities. XP-inspired automated testing, CI, small changes, and review practices improve engineering quality.

### Workflow
`Backlog → Ready → In Progress → Review → Done`

Blocked work is documented on the issue instead of remaining invisible.

### Definition of Done
A task is Done only when:
- Acceptance criteria are met
- Relevant automated tests pass
- Existing tests pass
- Code is traceable to the issue
- Documentation is updated if needed
- CI passes
- Change is merged to main
- No known critical defect remains

### Branch rule
Use `feature/<issue-number>-<short-description>` for meaningful feature work.

### Pull request rule
PRs should reference the issue, summarize the change, explain testing, and pass CI. A second-person approval is only recorded if a real reviewer participates. For the current individual workflow, a documented self-review checklist is used instead.

### Sprint 0 target
- Repository and README
- Project record
- Backlog as issues
- Minimal running Flask skeleton
- At least one automated test
- GitHub Actions CI
- One issue → branch → commits → PR trace
- Sprint 1 goal

### Initial architecture
FixIt uses a small modular monolith. Microservices are intentionally not used because the problem does not justify independent deployment or scaling.

```mermaid
flowchart LR
    R[Resident Browser] --> W[Flask Web Application]
    M[Property Manager Browser] --> W
    W --> A[Authentication Module]
    W --> Q[Maintenance Request Module]
    W --> G[Management Module]
    A --> D[(SQLite Database)]
    Q --> D
    G --> D
```

Main logical areas:
- **Authentication:** login, logout, and role checks.
- **Maintenance Requests:** create, view, and later edit/cancel resident requests.
- **Management:** manager-only status, priority, and workflow actions.
- **Data layer:** persistent storage and integrity rules.

### Initial domain model
**User**
- id
- name
- email
- password_hash
- role

**MaintenanceRequest**
- id
- title
- description
- category
- priority
- status
- created_at
- updated_at
- resident_id

Relationship: one resident can own many maintenance requests.

### Sprint 0 review
Sprint 0 achieved the main setup goal:
- repository and README created,
- project record and backlog established,
- workflow and Definition of Done documented,
- minimal Flask application skeleton created,
- smoke tests added,
- GitHub Actions CI configured,
- issue → branch → pull request → merge trace demonstrated.

During the first CI runs, pytest failed because the application package was not on the Python import path in the GitHub Actions environment. The failure was kept visible instead of being hidden, recorded as issue #10, corrected through PR #11, and verified by a successful CI run.

The main limitation is that the project is currently being completed individually, while the course normally expects a team and a peer-reviewed pull request. No peer review is claimed.

### Sprint 0 retrospective
**What went well**
- Work was traceable through issues, branches, pull requests, commits, and CI.
- The first CI failure exposed a real setup problem early.
- The fix was handled as a separate issue and pull request.

**What could be improved**
- CI should be validated before considering a setup task complete.
- The project board and evidence links should be updated immediately when work changes state.

**Action for Sprint 1**
Before merging each Sprint 1 feature, verify that its acceptance criteria are represented by automated tests where practical and confirm CI is green before marking the issue Done.

### Sprint 1 goal
Deliver the first usable end-to-end maintenance reporting flow: a resident can submit a maintenance request and a property manager can see it.


---

## Lab 04 — Sprint 1 planning

Planning date: 1 December 2026.

### Sprint goal

A resident can submit a maintenance request, and a property manager can view the saved request.

### Selected backlog items

| Order | Issue | Planned outcome | Rough effort |
| --- | --- | --- | --- |
| 1 | [#1 Authentication and user roles](https://github.com/eniskaandemir/fixit-maintenance-system/issues/1) | Define permissions and support a minimal sign-in flow for both roles. | 2–3 hours |
| 2 | [#2 Create maintenance request](https://github.com/eniskaandemir/fixit-maintenance-system/issues/2) | A resident submits a valid request; it is saved with status New. | 2–3 hours |
| 3 | [#4 Manager request list](https://github.com/eniskaandemir/fixit-maintenance-system/issues/4) | A manager can view the saved request and its details. | 1–2 hours |
| 4 | [#3 Resident request list](https://github.com/eniskaandemir/fixit-maintenance-system/issues/3) | A resident can confirm that their request was saved and view only their own requests. | 1–2 hours |

Authentication and permissions come first because both sides of the journey depend on them. Request creation and the manager list deliver the main user outcome. The resident list is included because the existing create-request acceptance criteria require the request to appear there.

Capacity assumption: one contributor, with a provisional planning range of 6–10 hours including implementation, testing, self-review and integration. This is an estimate, not recorded time spent or confirmed availability. Reassess the scope if available time is insufficient.

The next candidate, [#5 Update request status](https://github.com/eniskaandemir/fixit-maintenance-system/issues/5), remains in the product backlog alongside priority, filtering, and other unfinished work. Do not mark an incomplete item Done.

### Planned vertical slice and review

Use a minimal browser interface, Flask domain behavior and SQLite persistence. The review should demonstrate:

- Sign in as a resident and submit a request with title, description and category.
- Confirm that the request is stored with status New and appears in the resident's own list.
- Sign in as a property manager and open the submitted request.
- Show that missing required fields are rejected, and that residents cannot access manager-only pages or another resident's private requests.

### Implementation and quality plan

Use issue-linked branches and pull requests. Check existing acceptance criteria before merge, add automated tests for the successful journey and relevant failure cases, and verify CI. Record actual review evidence; self-review is not peer approval.

### Progress and feedback

Planning only at this stage. Implementation, merged PRs, feature test results and stakeholder feedback are pending. Record actual evidence and any unfinished work here as Sprint 1 progresses. Seek feedback from a real stakeholder once the increment is runnable.


### Lab 04 implementation evidence

| Issue | Outcome | Merged pull request | CI |
| --- | --- | --- | --- |
| [#1 Authentication and user roles](https://github.com/eniskaandemir/fixit-maintenance-system/issues/1) | Session login/logout, role definitions and hashed password storage | [#12](https://github.com/eniskaandemir/fixit-maintenance-system/pull/12) | [Passed](https://github.com/eniskaandemir/fixit-maintenance-system/actions/runs/46700758884) |
| [#2 Create maintenance request](https://github.com/eniskaandemir/fixit-maintenance-system/issues/2) | Resident-only form, validation and SQLite persistence | [#13](https://github.com/eniskaandemir/fixit-maintenance-system/pull/13) | [Passed](https://github.com/eniskaandemir/fixit-maintenance-system/actions/runs/46703391974) |
| [#4 Manager request list](https://github.com/eniskaandemir/fixit-maintenance-system/issues/4) | Manager list and request details | [#14](https://github.com/eniskaandemir/fixit-maintenance-system/pull/14) | [Passed](https://github.com/eniskaandemir/fixit-maintenance-system/actions/runs/46705664459) |
| [#3 Resident request list](https://github.com/eniskaandemir/fixit-maintenance-system/issues/3) | Owner-filtered request list and private details | [#14](https://github.com/eniskaandemir/fixit-maintenance-system/pull/14) | [Passed](https://github.com/eniskaandemir/fixit-maintenance-system/actions/runs/46705664459) |

The two request-list stories were integrated in one pull request because they share the same retrieval logic, detail page and authorization rules.

### First vertical slice

The automated integration test signs in a resident, submits a request, verifies the saved request and its initial status New, and checks that a manager can see and open it. It also checks that another resident cannot view it. This connects the HTML interface, Flask application behavior and SQLite persistence.

Test evidence:
- [Authentication tests](https://github.com/eniskaandemir/fixit-maintenance-system/blob/main/tests/test_auth.py)
- [Request submission tests](https://github.com/eniskaandemir/fixit-maintenance-system/blob/main/tests/test_requests.py)
- [Request list and vertical slice tests](https://github.com/eniskaandemir/fixit-maintenance-system/blob/main/tests/test_request_lists.py)

All three feature PR CI runs passed before merge. The PR descriptions record technical inspection; independent peer review has not been performed.

### Demo and feedback

The first increment is available on main. The [README](https://github.com/eniskaandemir/fixit-maintenance-system/blob/main/README.md) contains the reproduction and demo steps.

Stakeholder demonstration and feedback: pending a real session with a potential user or stakeholder. Automated tests are evidence of behavior, not a substitute for user feedback.

### Remaining work

Status updates (#5), priority updates (#6) and filtering (#7) remain in the backlog. The full Sprint 1 review, retrospective and milestone record will be completed after the remaining Sprint 1 laboratory work. No stakeholder feedback or independent peer review is claimed.


---

## Lab 05 — Sprint 1 XP practice

### Backlog continuation

After the first vertical slice, the next backlog item selected was [#5 Update request status](https://github.com/eniskaandemir/fixit-maintenance-system/issues/5). It extends the existing resident-to-manager workflow: a manager can update a submitted request, and the resident can see the saved status. Priority and filtering remain separate backlog items.

### XP practice log

All three stages are recorded in [PR #15](https://github.com/eniskaandemir/fixit-maintenance-system/pull/15), with the original commits and CI history preserved.

| Practice / stage | Concrete change | Test evidence |
| --- | --- | --- |
| Test-first development — Red | [Tests committed before implementation](https://github.com/eniskaandemir/fixit-maintenance-system/commit/13752210221a0118e746b7403997297907471b22). The new status-update route and manager form were absent. | [CI: 11 failed, 23 passed](https://github.com/eniskaandemir/fixit-maintenance-system/actions/runs/47872783565) |
| Test-first development — Green | [Implementation commit](https://github.com/eniskaandemir/fixit-maintenance-system/commit/6c88a3996c47e8a8c8429457eaeb0638b10df64b) adds a manager-only form, valid-status checks, CSRF protection and a persistent SQLite update. | [CI: 34 passed](https://github.com/eniskaandemir/fixit-maintenance-system/actions/runs/47872994873) |
| Refactoring | [Refactor commit](https://github.com/eniskaandemir/fixit-maintenance-system/commit/b743025d77723b2f5cb92203135394146f8e6603) extracts the repeated manager-route authorization check into the manager_required decorator. | [CI: 34 passed](https://github.com/eniskaandemir/fixit-maintenance-system/actions/runs/47873501326) |
| Continuous integration | GitHub Actions ran the full suite for each stage. The expected failing run was retained and the feature was merged only after the refactor passed. | [Merged PR #15](https://github.com/eniskaandemir/fixit-maintenance-system/pull/15) |

Test source: [tests/test_request_status.py](https://github.com/eniskaandemir/fixit-maintenance-system/blob/main/tests/test_request_status.py).

### Review and learning

Technical inspection covered behavior, design, tests and readability. The feature enforces the manager role, validates allowed status values, uses a parameterized database update and makes the saved status visible to the resident. Centralizing the repeated route check reduces duplication and gives future manager routes a reusable authorization mechanism. The unchanged passing tests provide evidence that the refactor preserved the tested behavior.

The test-first sequence made the expected behavior and failure cases explicit before implementation. Continuous integration exposed the missing behavior and verified both implementation and refactoring. Passing tests do not establish that every deployment or usability scenario is covered.

This project is currently individual. Reviewing a teammate's pull request and responding to teammate feedback could not be completed; technical inspection and automated tests are recorded instead, without claiming independent peer review.

### Current outcome and remaining work

Issue #5 is implemented and merged. Automated tests verify status persistence, resident visibility, invalid inputs, access restrictions, CSRF and missing requests. A manual browser check of the new feature is still pending. Issues #6 and #7 remain in the backlog. The full Sprint 1 review and retrospective will be completed after Lab 06.


---

## Lab 06 — Sprint 1 review and retrospective

### Sprint review

The Sprint 1 goal was to deliver a working resident-to-manager maintenance reporting flow. The goal was achieved, and the status-update story was added during Lab 05. The application was run locally on Windows and the resident and manager journeys were manually checked.

| Completed story | Acceptance criteria evidence | Merged PR |
| --- | --- | --- |
| [#1 Authentication and user roles](https://github.com/eniskaandemir/fixit-maintenance-system/issues/1) | Resident and manager accounts, role-specific access, documented session authentication and security assumptions; authentication and permission tests. | [#12](https://github.com/eniskaandemir/fixit-maintenance-system/pull/12) |
| [#2 Create maintenance request](https://github.com/eniskaandemir/fixit-maintenance-system/issues/2) | A resident submitted a plumbing request; title, description, category, initial status New and creation timestamp were recorded. Invalid input is covered by automated tests. | [#13](https://github.com/eniskaandemir/fixit-maintenance-system/pull/13) |
| [#3 Resident request list](https://github.com/eniskaandemir/fixit-maintenance-system/issues/3) | The submitted request appeared in My requests with title, category, status and creation date. Cross-resident privacy is covered by automated tests. | [#14](https://github.com/eniskaandemir/fixit-maintenance-system/pull/14) |
| [#4 Manager request list](https://github.com/eniskaandemir/fixit-maintenance-system/issues/4) | The manager opened the same submitted request and its details. Manager-only access is covered by automated tests. | [#14](https://github.com/eniskaandemir/fixit-maintenance-system/pull/14) |
| [#5 Update request status](https://github.com/eniskaandemir/fixit-maintenance-system/issues/5) | The manager changed the request from New to In Progress; the resident subsequently saw In Progress. Persistence, invalid status values, unauthorized access and CSRF are covered by automated tests. | [#15](https://github.com/eniskaandemir/fixit-maintenance-system/pull/15) |

Verification: 34 tests passed in the local Windows test run. The [refactor CI](https://github.com/eniskaandemir/fixit-maintenance-system/actions/runs/47873501326) and [main branch CI](https://github.com/eniskaandemir/fixit-maintenance-system/actions/runs/47874799196) passed. The [README](https://github.com/eniskaandemir/fixit-maintenance-system/blob/main/README.md) contains the reproduction steps.

### Feedback and updated product backlog

The manual walkthrough confirmed that the resident-to-manager workflow and status visibility work. This was an internal functional check, not an external stakeholder review. The interface remains basic HTML, and independent stakeholder feedback has not yet been collected. No stakeholder opinion is attributed or invented.

The remaining items were refined using the implemented workflow, value and dependency. Both remain open in the same backlog:

| Order | Issue | Reason |
| --- | --- | --- |
| 1 | [#6 Set request priority](https://github.com/eniskaandemir/fixit-maintenance-system/issues/6) | Enables managers to distinguish urgent maintenance work; creates useful priority data before filtering. |
| 2 | [#7 Filter maintenance requests](https://github.com/eniskaandemir/fixit-maintenance-system/issues/7) | Makes larger request lists easier to navigate once meaningful priority values can be assigned. |

Acceptance criteria were added to both issues. This is a provisional ordering based on internal inspection; revisit it when actual stakeholder feedback is received. Neither feature is claimed as delivered in Sprint 1.

### Flow inspection

The GitHub issue records show five completed Sprint 1 stories (#1–#5), two open backlog stories (#6–#7), and two completed Sprint 0 tasks (#8 and #10). Sprint 1 throughput is five completed stories over the iteration; it is not a measure of individual productivity.

The issue creation-to-closure interval was approximately seven days for #1–#4 and thirteen days for #5. The remaining open issues have been in the backlog for approximately thirteen days. These are elapsed issue-record intervals, not hours of active work. Exact cycle times are not reported because active-start timestamps from the project board have not been independently retrieved.

The intended board state after Sprint 1 is seven Done, two Backlog, and no active development or review items. Verify this against the live [project board](https://github.com/users/eniskaandemir/projects/1).

### Working policies for Sprint 2

Retain Scrum with XP practices and add explicit flow policies. Proposed manual WIP limits are one item in In Progress and one in Review, with no new feature started while review or CI needs attention. These are working policies, not a claim that GitHub automatically enforces limits.

- Backlog: ordered candidate stories; no active implementation.
- Ready: acceptance criteria and dependencies are sufficiently clear.
- In Progress: pull the highest-priority ready story when capacity is available.
- Review: implementation and test evidence are available; check acceptance criteria and CI before merge.
- Done: the Definition of Done is met and the change is merged.
- Blocked: record the reason on the issue; if unresolved by the next lab, investigate or ask the instructor for help.

### Retrospective

- Keep: test-first development and CI. The status feature demonstrated an actual red–green–refactor sequence.
- Impediment: individual working mode limits independent review and external feedback. The absence of a teammate is not represented as a completed peer review.
- Improvement for Sprint 2: finish one active feature before starting another, and record its acceptance-criteria check, test result and CI link before moving it to Done.
- Owner: the sole project contributor.
- Success check: at Sprint 2 review, inspect board history for the proposed WIP limit and verify that 100% of completed feature issues have linked test and passing CI evidence. Record any exception and its cause. Compare whether review or CI waiting prevented completion.
- Feedback follow-up: arrange a real walkthrough with a potential user and record their actual observations; reconsider backlog order if the feedback changes priorities.

### Milestone status

The technical increment, review evidence, provisional backlog refinement and retrospective action are recorded. Independent peer review and stakeholder feedback remain incomplete. Sprint 2 planning will use the revised backlog. Checkpoint 02 submission is a separate Moodle step.
