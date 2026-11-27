# Test report templates

Match the report to the audience and decision. Put the build, environment, date range, scope and overall finding in the first screen. Link the full rule/case/run matrix and verified defect records from the detail. Use the project's approved format when supplied.

## Progress report

```markdown
# [Release or feature] test progress — [report date and timezone]

- Audience and reporting window
- Candidate build, confirmed scope and changes since last report
- Judged completion and pass rate with denominators
- Planned / passed / failed / blocked / skipped / not run
- Progress since last report, reasons for changes to the denominator
- High-risk areas, affected case IDs and evidence
- Decisions needed, action owners and target dates
```

Report trends under comparable scope. If the population or build changed, provide the previous identity and the new basis for the comparison.

## Completion report

```markdown
# [Feature/release] test completion — [date]

## Summary and scope
[Candidate, test basis and dates, environment matrix, scope by module, exclusions, overall outcome.]

## Verification results
| Environment and build | Planned | Passed | Failed | Blocked | Skipped | Not run | Judged / planned | Passed / judged |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |

## Coverage and evidence
| Requirement/risk/point | Coverage unit | Case IDs | Observed results | Run/evidence location | Gap |
| --- | --- | --- | --- | --- | --- |

## Defects and retests
| Issue | Severity and priority | Impact | Current state | Cases/attempts | Evidence | Next action and owner |
| --- | --- | --- | --- | --- | --- | --- |

## Exit criteria and remaining risk
| Approved criterion | Met / Unmet / Unknown | Evidence | Decision or action owner |
| --- | --- | --- | --- |

## Recommendation and follow-up
[Recommendation, unresolved risks and their effect, owners, conditions, relevant retests and rollback triggers.]
```

## Targeted defect retest

Use original issue and symptom, expected behavior with source, original and candidate builds, data/environment scope, run IDs and outcomes, matching evidence, regression directly observed, limitations, and ticket disposition if recorded. Give one row per case/variant/environment. Keep the historical failed attempt accessible even if a candidate has a passing result.

## Release assessment

Start with the recommended decision and the relevant candidate. Show the approved gates one by one, including their basis and whether each is `Met`, `Unmet`, or `Unknown`. Report open issues and accepted exceptions with evidence, impact, owner, compensating control, expiration, and trigger for follow-up or rollback. Record actual approval separately if it exists. Use `Insufficient evidence` when the available tests or policy cannot support a release decision.

## Rollout verification

```markdown
# [Release] rollout verification

- Deployed build, rollout slice or cohort, environment, flags, UTC offset and observation window
- Approved test identity and observed entry conditions
- Release owner, operational dashboard and approved stop/rollback thresholds

| Check or signal | Scope and expected behavior | Time | Observed result | Evidence and disposition |
| --- | --- | --- | --- | --- |

- Impacted issues, monitoring omissions, remaining watch window, and next owner action
- Release action, authorized decision owner and time if recorded
```

## Quality retrospective

```markdown
# [Feature or release] quality retrospective

- Evidence window, incident or defect IDs, and review participants/owners
- Timeline of the requirement, change, first detectable condition, actual discovery and disposition
- Earliest credible prevention or detection point and evidence for the conclusion

| Observation and evidence | Contributing condition or hypothesis | Preventive action | Owner and date | Verification measure and evidence |
| --- | --- | --- | --- | --- |

- Updated assets, such as rule, case, fixture, automation, smoke suite, telemetry or SOP
- Follow-up date and remaining questions
```

Compare quality metrics only across documented comparable scopes. Use a known observation window and agreed denominator for indicators such as escaped defects, reopened issues and automated regression coverage. Preserve the evidence behind a trend and investigate the causes before assigning action.

## Verify before sharing

- Reconcile the statuses in the stated scope to the inventory. Show pass rate and judged completion as fractions and percentages. Mark unavailable denominators as `N/A`.
- Check that every material claim cites an observed build/environment, run, defect or authorized decision. Call out open questions, untested variants and dependency substitutions.
- Resolve contradictory scope or totals with the user before publishing the affected section. Summarize the remaining risks with a concrete next verification, decision owner and due date if known.

[Metrics and decision rules](reporting-and-release.md) · [Worked report](quantity-completion-report.md)
