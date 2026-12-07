# Sprint 1 Increment and Review — FixIt

## Project and evidence links

- Project: FixIt — Apartment Maintenance Request System
- Member: sole contributor (GitHub account: eniskaandemir; full name in the Moodle submission).
- [Repository](https://github.com/eniskaandemir/fixit-maintenance-system)
- [Identified working increment — commit 5335049](https://github.com/eniskaandemir/fixit-maintenance-system/tree/5335049c2fd188867f7426ba46091b285bd6ae9a)
- [Setup and demonstration instructions at this version](https://github.com/eniskaandemir/fixit-maintenance-system/blob/5335049c2fd188867f7426ba46091b285bd6ae9a/README.md)
- [Project board](https://github.com/users/eniskaandemir/projects/1)
- [Living project report](https://github.com/eniskaandemir/fixit-maintenance-system/blob/main/docs/PROJECT_DOCUMENTATION.md)
- [Issue backlog](https://github.com/eniskaandemir/fixit-maintenance-system/issues)

## Sprint goal and scope

A resident can submit a maintenance request and a property manager can view the saved request. The original selection was #1, #2, #4 and #3. After the first vertical slice, #5 was selected in Lab 05 to make request progress visible to the resident.

## Completed stories and acceptance criteria

| Issue | Demonstrated outcome | Merged PR |
| --- | --- | --- |
| [#1 Authentication and roles](https://github.com/eniskaandemir/fixit-maintenance-system/issues/1) | Resident and manager accounts, session login/logout, documented roles and permission checks. | [#12](https://github.com/eniskaandemir/fixit-maintenance-system/pull/12) |
| [#2 Create maintenance request](https://github.com/eniskaandemir/fixit-maintenance-system/issues/2) | A valid request was stored with required fields, status New and a creation timestamp. Invalid input is rejected. | [#13](https://github.com/eniskaandemir/fixit-maintenance-system/pull/13) |
| [#4 Manager request list](https://github.com/eniskaandemir/fixit-maintenance-system/issues/4) | A manager can view submitted requests and open their details; residents cannot access manager-only pages. | [#14](https://github.com/eniskaandemir/fixit-maintenance-system/pull/14) |
| [#3 Resident request list](https://github.com/eniskaandemir/fixit-maintenance-system/issues/3) | Residents can view their own requests with title, category, status and creation date. Tests verify cross-resident privacy. | [#14](https://github.com/eniskaandemir/fixit-maintenance-system/pull/14) |
| [#5 Update request status](https://github.com/eniskaandemir/fixit-maintenance-system/issues/5) | Managers can save allowed status values, and residents see the change. Invalid values and unauthorized updates are rejected. | [#15](https://github.com/eniskaandemir/fixit-maintenance-system/pull/15) |

All five selected stories are closed and their changes merged. The remaining product backlog items [#6 Set request priority](https://github.com/eniskaandemir/fixit-maintenance-system/issues/6) and [#7 Filter maintenance requests](https://github.com/eniskaandemir/fixit-maintenance-system/issues/7) are open and were not committed to the Sprint 1 scope.

## Tests and XP evidence

The local Windows test run reported 34 passed. CI passed for all merged feature PRs, and the identified increment has a [successful main-branch CI run](https://github.com/eniskaandemir/fixit-maintenance-system/actions/runs/47946238658).

- [Authentication CI](https://github.com/eniskaandemir/fixit-maintenance-system/actions/runs/46700758884)
- [Request submission CI](https://github.com/eniskaandemir/fixit-maintenance-system/actions/runs/46703391974)
- [Vertical slice CI](https://github.com/eniskaandemir/fixit-maintenance-system/actions/runs/46705664459)
- [Status update test-first run: 11 failed, 23 passed](https://github.com/eniskaandemir/fixit-maintenance-system/actions/runs/47872783565)
- [Status update implementation: 34 passed](https://github.com/eniskaandemir/fixit-maintenance-system/actions/runs/47872994873)
- [Refactoring: 34 passed](https://github.com/eniskaandemir/fixit-maintenance-system/actions/runs/47873501326)
- [Automated test sources](https://github.com/eniskaandemir/fixit-maintenance-system/tree/5335049c2fd188867f7426ba46091b285bd6ae9a/tests)

The initial failing tests in the status story were expected because the new behavior had not yet been implemented. The original Red–Green–Refactor commits remain available in PR #15.

## Review and feedback

The local browser walkthrough verified resident login, request creation and listing, manager login, request details and status updates. The manager changed the sample request from New to In Progress, and the resident subsequently saw the updated value.

This was an internal functional walkthrough, not an independent stakeholder review. The project is currently individual; independent peer review and stakeholder feedback have not been obtained. Technical inspection and automated test evidence are recorded instead. Usability and stakeholder priorities remain unvalidated.

## Backlog changes

Issue #5 was added to the Sprint 1 selection during Lab 05. For Sprint 2, the provisional order is #6 followed by #7. Priority management should precede filtering by priority. Both issues now have observable acceptance criteria. The ordering is based on technical dependency and user value, not claimed stakeholder feedback.

## Process problem and dated evidence

Independent review was unavailable in the individual working arrangement. PR #15 was opened and merged on 7 December 2026; its verification notes explicitly record that no independent teammate review took place. [PR #15](https://github.com/eniskaandemir/fixit-maintenance-system/pull/15) provides the dated history. Passing CI and technical inspection reduce some risks but do not replace independent review.

In addition, the remaining backlog items #6 and #7 were opened on 24 November and refined with acceptance criteria on 7 December 2026 (UTC). They aged for approximately thirteen days before this refinement. This is backlog aging, not active development time or evidence of a blocker. Exact cycle times are not claimed.

## Retrospective and Sprint 2 action

- Keep: test-first development and continuous integration.
- Impediment: limited independent review and external feedback.
- Action: work on one active feature at a time; before marking an item Done, record its acceptance-criteria check, test result and passing CI link.
- Owner: sole project contributor.
- Success measure: at Sprint 2 review, verify that 100% of completed feature issues have linked test and passing CI evidence, and inspect board history against the proposed WIP limits (In Progress: 1; Review: 1).
- Follow-up: obtain a real stakeholder walkthrough and reconsider priorities based on actual observations.

## Current product and uncertainties

The local Flask/SQLite application supports role-based login, maintenance request creation, resident and manager lists, request details and manager status updates. Priority editing and filtering remain unfinished. The basic interface, external user feedback, deployment security and production behavior remain to be evaluated. No independent peer review is claimed.

The repository and project board were made public; live repository and issue history are retained. The identified increment link remains fixed even as future sprints change main.
