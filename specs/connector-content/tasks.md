# CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Order is producer first.

- [x] T001 [US1] CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R001 Default content.
- [x] T002 [US1] CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R002 Declare access contracts for the competency reads of ciso-assistant-api.
- [x] T003 [US1] CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R003 Pack extends only the core ontology.
- [ ] T004 [US1] CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R001.1 Split the tool-use contracts, surface links and business roles into contiguous-run modules under the 300-line cap; the declarations keep their order and content and the rendered `contracts.ttl` and served surface stay unchanged.
- [ ] T005 [US1] CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R004 Serve the surface through the package aggregator: keep the declaration module as the re-export, keep the served surface byte-identical and bind the differential test.
- [x] T006 [US1] CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R005 Compliance assessments anchor the control evidence link.
- [ ] T007 [US1] CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R006 Commit the narration source (docs/video/script.json + scene.json) and the scene content digest record.
- [ ] T008 [US1] CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R007 Bind the contract test, embed the video by release asset URL in README.md and keep the digest record in step with the sources.
- [ ] T009 [US1] CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R008 Commit the narration source (docs/video/script.json + scene.json) and the scene content digest record.
- [ ] T010 [US1] CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R009 Bind the contract test, embed the video by release asset URL in README.md and keep the digest record in step with the sources.
