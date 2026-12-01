# Defect impact, fix priority and disposition

## Basis

ISTQB CTFL v4.0.1 section 5.5 identifies impact, fix priority, status, environment, expected/actual behavior and evidence as distinct defect-report information. It gives examples of states; the workflow and numeric scale belong to the team. Azure Boards documents independent severity and priority, including a severe impact that can have lower scheduling priority. Jira distinguishes workflow status from the resolution explaining why work ended. [ISTQB CTFL](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf) · [Microsoft bug management](https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/manage-bugs?view=azure-devops) · [Jira statuses, priorities and resolutions](https://support.atlassian.com/jira-cloud-administration/docs/what-are-issue-statuses-priorities-and-resolutions/)

## Suggested fallback when a project has no scale

This is the QA Workbench default, adaptable to the target tracker. Case execution priority has its own meaning and does not determine defect severity.

| Severity | What the evidence shows |
| --- | --- |
| S1 Critical | A critical service or journey is unusable with no viable workaround, or serious data loss/corruption is established. |
| S2 High | A major function is wrong or unavailable; the workaround is limited or costly. State which users and records are affected. |
| S3 Medium | A bounded functional discrepancy with an acceptable alternative; the main journey can complete. |
| S4 Low | Minor usability, presentation or cosmetic defect with limited documented impact. An accessibility barrier can be more severe based on its actual impact. |

| Proposed fix priority | Scheduling decision |
| --- | --- |
| P1 Immediate | Address now because of current exposure, a release stop, or a time-critical commitment. |
| P2 High | Schedule for the target release or another named near-term window. |
| P3 Normal | Plan through the regular backlog; document the workaround or residual risk. |
| P4 Low | Defer routinely with an owner or revisit trigger when relevant. |

Rate impact using confirmed scope, affected journey and workaround. Rank urgency using exposure, timing, obligations and risk. A conspicuous low-impact typo on a launch screen can justify high priority. A rare crash in a feature disabled for release can remain high severity with lower priority. Never estimate a numerical impact, priority deadline or production reach without evidence. An ambiguous requirement is a clarification item until there is an agreed expectation; it is not an automatic severity grade.

## Lifecycle and decisions

Default new drafts to **Open**. The ordinary path is Open → In progress → Ready for verification → Closed. A developer supplies the fix build, and QA retests before closure. If the original failure remains, use Reopened and link the failed verification attempt. Use the project's status names when writing to a configured tracker.

- **Deferred** is appropriate when work remains actionable but is postponed. Record owner, reason and revisit date or trigger; do not count it as fixed.
- **Will not fix** is an intentional resolution when the authorized owner accepts the risk or rejects the change. Record the rationale and scope. It need not be a separate workflow status. Duplicate and Cannot reproduce may likewise be resolution reasons when the team's tracker uses them. Link the original issue or observations.
- Status and closure authority come from the tracker policy. Do not mark a new report resolved as a default or claim verification for a fix with no retest evidence.
