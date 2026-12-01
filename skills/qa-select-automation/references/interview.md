# Asking the tester

Consult the current task, supplied documents, repository and prior answers first. Match the user's language. A handoff carries the decision with it. Do not turn these prompts into a fixed questionnaire.

| Condition | Ask a question about the decision | Continue while it is open |
| --- | --- | --- |
| Two business interpretations change the result | “A was bought two hours ago with 28 days remaining. Does it qualify, and which value changes?” | Design confirmed branches; mark disputed outcomes with a question ID. |
| No established UI stack | Present viable tools, languages and concrete reasons. “Which one should I use?” | Write the flow, fixtures and independent assertions. |
| More than one maintained suite | “Do you want this in the component suite for rendering or the browser suite for the final order?” | Map each observation to the relevant layer. |
| Scope of the action is ambiguous | “Do you want test code only, or an actual run? Which sandbox/build and test tenant apply?” | Draft the reproducible case or runner command. |
| Shared test data or external effects | “Which disposable account and reset are available? Which external dependency should be real?” | Prepare a fixture specification. Ask for a secret reference, never the secret value. |
| Unknown performance criterion | “Which operation, traffic mix, p95 limit and environment decide the result?” | Draft a parameterized scenario with acceptance pending. |
| User requested a report but has only designs | Ask for the build and actual attempts needed for the requested verdict. | Provide design coverage and identify the unknown denominator. |

A question should name the observation or deliverable it changes. Usually one or two decisions per turn is enough. Prefer short option labels plus one trade-off; allow free text or delegated choice. If the host is noninteractive, return the unanswered choice and neutral work. Never manufacture approval. Previously confirmed answers, named tools and explicit delegation need no repeat confirmation.
