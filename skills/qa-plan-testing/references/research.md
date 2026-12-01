# Research and source notes

## Testing standards and methods

| Source | How QA Workbench applies it |
| --- | --- |
| [ISTQB CTFL v4.0.1 syllabus](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf) | Test basis and traceability, lifecycle distinctions, equivalence partitions, boundary values, decision tables, state transitions, risk and completion. See sections 1.4, 2, 4, and 5. |
| [ISO/IEC/IEEE 29119 series](https://www.iso.org/standard/81291.html) | Use the general concepts and consult the applicable parts on lifecycle processes, documentation, and design when the project adopts ISO/IEC/IEEE. |
| [ISO/IEC 25010 product quality model](https://www.iso.org/standard/78176.html) | Review relevant product quality dimensions when selecting functional and nonfunctional coverage. |
| [NIST SP 800-142, Practical Combinatorial Testing](https://csrc.nist.gov/pubs/sp/800/142/final) | Constrained input combinations and explicit interaction coverage. Keep risk-critical cases in the plan. |
| [NASA Software Test Procedures](https://swehb.nasa.gov/display/SWEHBVD/5.10+-+Software+Test+Procedures) | Relate requirements to step-by-step procedures, prerequisites, expected results and acceptance evidence. |

QA Workbench defines its own document fields, case IDs, Xmind content and visual review guidance, and marker conventions. Use the standard and edition named in the project for any compliance claim.

## Public automation and Skill practices

- Separate plan, generation, and maintenance responsibilities. The public Playwright implementation illustrates how explicit acceptance and existing fixtures guide automated test generation. [Microsoft Playwright Test Agents](https://playwright.dev/docs/test-agents)
- Inspect the product's observable state before choosing actions and assertions in an authorized run. Use project-specific readiness conditions and direct observations. [Anthropic webapp-testing Skill](https://github.com/anthropics/skills/blob/main/skills/webapp-testing/SKILL.md) · [Playwright best practices](https://playwright.dev/docs/best-practices)
- Scope request matching and record controlled responses. Use fixture reset and label the replaced dependency. Keep fixed critical boundary inputs and record a seed or replay value for generated data. [Playwright API mocking](https://playwright.dev/docs/mock) · [pytest fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html) · [Faker seed control](https://github.com/joke2k/faker/blob/master/README.rst#seeding-the-generator)
- Keep an observed command result attached to any claimed run outcome. Compare it with the actual scope and preserve raw failure evidence. [Superpowers verification Skill](https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md)
