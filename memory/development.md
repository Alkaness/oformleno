# Current user decisions

- **T038–T040 second AFM guide, ZI coursework warnings, short names (2026-12-13).**
  The user asked for AFM Startup Development Technologies next to Financial
  Literacy with one set of rules; the formatting sections match word for word
  except the volume. For the ZI coursework the user decided: a missing new page is
  an error only for chapters and a warning for the introduction, conclusions and
  source list; spacing from 1.0 to 1.15 in the source list and large tables is a
  warning that quotes the supervisor clause, exactly 1.5 is correct, and any other
  value, including 1.2–1.4, is an error (this replaced the first 1.0–1.5 limit). Two extensions are ours, not the user's: the warning also covers the
  other named parts (contents, abstract, abbreviations, appendices), and every
  table counts as large because the guide gives no threshold. The laboratory rules
  stay unchanged. The selector shows `applicability.short_department`
  and `short_name` so that they fit 375 px; the full names stay in “Вимоги методички”. The user requested commit and push to
  `001-mvp-checker` and reboots the Streamlit app personally. Published as
  fd7070b; CI passed and all nine guides were verified on the public site at 375
  and 1440 px before any reboot, with synthetic documents only. The short
  department names and the final spacing limits followed in 81c3cd8 (T042–T044),
  verified on the public site at 375 px.
- **T035–T037 AFM and ZI profiles (2026-12-12).** The user supplied seven more
  guides and chose three new profiles: AFM Financial Literacy control work, ZI
  Information Security Audit coursework, and one shared profile for laboratory
  works 1–4 of that discipline. Laboratory work 5 is left out because its guide
  sets no formatting. The user also chose commit and push to `001-mvp-checker`,
  which updates the public site. Requirements that existing rules cannot check
  reliably are manual checks; no rule code was added. The upgrade rehearsal found
  that a deploy with only new YAML files kept the old guide list, so
  `is_current()` now watches `rulesets/*.yaml` too. Tested on synthetic documents
  only, not on student works. Published as 7ca9a5e; CI passed and all eight
  guides were verified on the public site.
- **T027–T033 four economics profiles complete locally (2026-12-12).** The user
  supplied four guides and asked for selectable profiles next to EOM: MMP
  International Economics 2026, MMP International Business 2025, TPE
  Macroeconomics 2025 and EPI Enterprise Economics 2021. This replaces the
  earlier “one EOM profile” scope; EOM stays the default. The guides stay in the
  ignored `metodychky_src/` and must never be committed, because parts of them
  are not public. User decisions: read “1 пт” line spacing as single, treat the
  203 x 288 mm paper as A4, do not check the line count, the 3-interval gap or
  the drawing font. The original guide wins over the user's excerpts. The
  profiles have been tested on synthetic documents only, not on student works.
  Guides and department requests go to the Telegram link that the user set on
  2026-12-12; `LEAD_FORM_URL` stays unset for now, and the user has set
  `GOATCOUNTER_CODE` in Streamlit Cloud. Commit and push to `001-mvp-checker`
  were requested. Commit 41c2a1d
  broke uploads on the public site: the running older model rejected new key
  fields in the EOM YAML. Commit 3da9948 fixed that, but on-demand imports then
  mixed new rules with the older model. The app now re-imports the package when
  its files changed. Before a push, start the previous release, open the site,
  copy the new files over it and upload a demo, as Streamlit Cloud does.
- **T026 pricing fake-door test complete locally (2026-12-12).** The user set
  the prices (0, 29, 149 per semester, 20 per student per year), the dialog
  text, the event names and the hypothesis: at least 10% of landing visitors
  click “Купити”. This replaces the earlier “Ціни ще не оголошено” decision for
  the site; the Figma file still shows the old pricing block and has no mockup
  of the plans or the dialog. No real payment is implemented, and the checker
  does not enforce the plan limits. GoatCounter is the only permitted third
  party and loads only when the `GOATCOUNTER_CODE` secret is set.
  `LEAD_FORM_URL` shows “Залишити пошту”. Ask the user for the form URL and the
  field id before adding a plan prefill. The user requested commit and push to
  `001-mvp-checker`, which also updates the public Streamlit app.
- **T025 landing complete locally (2026-12-12).** The user asked to build the
  landing 1:1 from Figma if the site had none; it had none. `/` now shows the
  landing and `/?view=check` the checker. Cyrillic uses static Noto Sans 2.008
  because the current Google Fonts build (2.015) is narrower and wraps lines
  differently from Figma. Report cards are illustrations; the copy that invites
  the reader to open a sample report has no target page yet, which is a user
  decision. The user approved commit and push to `001-mvp-checker` on
  2026-12-12, knowing that this branch also updates the public Streamlit app.
- **T024 publication verified (2026-11-21).** Audited25 source/test/Markdown
  paths only; no student docs/private/tmp artifacts or scanned credential/email
  patterns. Mandatory hook passed document guard/Ruff/format/931pytest on
  Python3.12.3. Normal push published source93e47bbe67e2a041ef8219d4ceecca8cbd527a23
  to existingpublic001-mvp-checker; exact-SHA CI44907188105 completed/success.
  Actual anonymous hosted generated-document run at13:09:52UTC passed:
  12errors/11fixable/7manual ->1R08/0fixable/7manual, ordinarydefault, closed
  manualgroups, anchoropen/focus, nested evidence, rerenderclosed, actualclicked
  downloadmatchesBlob, savedDOCXreopened, newmathTNR/structuraljustifyverified,
  text/fields/tables/non-mainZIPpreserved, inputimmutable, reset/revocation,
  mobileuploadcontrol. Onlysyntheticdocs uploaded. Firstunfocusedanchorprobe
  and secondlocalXMLvalidatorerror archived separately; Page.bringToFront and
  canonicalserialization fixed the probe, no product changes. ThirdfullPASS
  at tmp/t024/hosted-browser-evidence.json. No userCloudreboot needed; no direct
  hostedGitSHA endpoint, only observed newbehavior afterbranchpush. Record:
  specs/001-mvp-checker/feedback-release-verification.md. Historicalindependent
  23/38recall and reused38/38regression remain distinct; genericTasteFAIL30
  remains unchanged/disclosed. Final documentation publication and its CI are
  within this authorized release; no new feature/design/research task follows.
- **Publication continuation authorized (2026-11-21).** User said “continue”
  immediately after the completed T022/T023 result and “Ready for commit and
  push.” Proceed with publication of the reviewed T021/T021a/T022/T023 source,
  tests and documentation only to existing public Alkaness/oformleno branch
  001-mvp-checker. This resumes the concrete proposed commit/push step; the
  branch also updates the existing Streamlit deployment. Audit paths/content,
  preserve private artifacts and baseline validation evidence, commit with the
  mandatory hook, push without force, verify exact-SHA CI and run the real
  anonymous generated-document upload/fix/download/reset workflow. Record only
  observed results. Track this release as T024, without new product features,
  survey collection, student-work publication, R09fix or visual redesign.
- **T022 and T023 complete locally (2026-11-18).** T023 updates only current
  README/spec survey/scope prose and completion notes: supplied24responses,
  67%lostpoints,13/24distrust, IT14/24, secondyear17/24. Sample-only inference
  explicit; additional15–20other-specialty responses are not invented or
  collected. Unrefreshed3.9/3.8/2.7mean claims removed from current summary.
  Source described as supplied aggregate, no rawresponseaudit claim. Intro,
  users and scenario consistently oneEOMprofile; inactiveAFMreference and
  intendedpublicGitHub unchanged. Read-only Sol review has no findings; stale
  survey claims absent in both files;52local links resolve, guard/whitespace
  pass. No runtime changes after931fulltests/121targeted T022 pass, so unchanged
  suite not repeated for prose. Final full-width screenshots1440/1024/820/768/
  390 also inspected; all native controls/evidence/print checks pass. Generic
  visual gate remains exactlyFAIL30round1, not an overall visual pass; exact
  open targets and scope in manual-findings-verification.md. Both authorized
  tasks now checked. No commit/push/deploy/newCI, new research, R09fix or
  secondruleset. Report completion and leave publication/further work to a
  subsequent user instruction. All earlier validation/fix changes stay local.
- **T022 complete; T023 now active (2026-11-18).** One initially closed
  secondary 'Перевірте самі' block with compact rule disclosures now preserves
  every finding/evidence/location/value and original Report/JSON. Error list
  and copy actions retain prominence. Native summary keyboard, focus, embedded
  link expansion, rerender/reset, actual corrected Blob bytes, zero-error
  incomplete notice and1357findings pass. Chrome147 print/PDF includes evidence
  inside both closed levels. First sandbox/probe failures are archived; fresh
  profile + activated offline tab pass. No second browser was launched by the
  CDP probe; unmodified Taste scripts own browser lifetime.931fulltests and
  121targeted passed; Ruff93formatted, JS syntax/guard/whitespace pass.
  Selected MCP inspected original Figma; final new states553:197/59/111/144
  visually verified, originals preserved. First desktop draft with incomplete
  Cyrillic export hidden; final closed state derives from verified open frame.
  Responsive shots1440/1024/820/768/390 inspected,320narrowwalk zero findings.
  Generic consistency142FAIL/36WARN, layout18edgeheuristics, gateFAIL30round1;
  all retained in manual-findings-verification.md. User-requested disclosure
  takes precedence over generic no-accordion recipe; no kit edits/waivers or
  claim of visual gate pass. Standalone HTML perf0FAIL/0WARN; exact-evidence
  punctuation copy WARN kept. No real works accessed, commit/push/deploy/newCI.
  Continue only authorized T023 doc corrections, no further runtime/design work.
- **T022 then T023 authorized (2026-11-18).** User said “do the two planned
  tasks then” after the remaining-work summary. Finish T022 grouped manual
  findings first, then T023 survey corrections/sample limits/EOM scope, one
  task at a time. T022 changes presentation only: preserve every reason,
  quotation/location/value and JSON finding; keep errors/copy actions primary.
  Apply selected local Figma+Taste workflow for report design. Continue to
  T023 after T022 verification without another approval request. No commit,
  push/deployment, outreach/new survey data, new holdout or R09fix authorized
  by this instruction. Earlier work remains in the working tree.
- **T021a complete locally (2026-11-18).** Minimal runtime changes: model
  supports ordinary U2200–22FF MathOperators through existing guarded hAnsi
  resolution; R06 recognizes configured structural-style ancestry as an
  alternative to literal title, preserving field/numbering/role uncertainty.
  R07 shares the guarded role and remains check-only. No YAML, quote or
  dependency changes. Spec/source notes record prior user clarifications.
  Generated regressions first reproduced misses; 30 added cases now pass.
  Read-only Sol exploration confirms25plainU2295runs/no localfieldblock in
  the5fontmisses. Independent R03/model and R06/edge/fix reviews have no
  blocking findings.232targetedtests passed; required fullchecks exit0:
  Ruff,92formatted,927pytest onPython3.12.3. Whitespace/documentguard pass.
  Private regression runtime dbe1a1de… at17:20:30–17:20:42UTC used identical
  baseline labels/artifacts with explicitly derived runtime binding; baseline
  ref/run/score hashes remain unchanged.127/127errors supported, core38/38,
  all15misses recovered,1429manual. Five saved/reopened copies have zero
  R01–R06errors and89residualR08/R09errors. Independent ZIP/XML comparison
  preserves tables, field instructions/markers, nonformatting content and
  other package payloads. All8originals+5selectedcopies remain unchanged.
  Evidence: `private/t014b/regression-2026-11-18/`; public detailed note
  `specs/001-mvp-checker/holdout-regression.md`. No Word/LOrendering claim;
  original60.53% independent result stays intact; these5nowdevelopmentdata.
  No commit/push/deployment/newCI or T022/T023/R09fix. Report this authorized
  task's completion; later work/publication needs its own authorization.
- **T021a defect fixes authorized (2026-11-18).** User replied “fix those”
  to the five missed R03 font violations and ten missed R06 structural-style
  headings. Implement only these two gaps and their copy-fix/preservation
  coverage as T021a; keep original T021 reference/run/results immutable.
  Add generated regression cases, rerun the five now-development works against
  unchanged reference labels and disclose the new run as regression evidence.
  Keep uncertain roles/fields/font mappings manual; no source/YAML tuning to
  improve the score. Record the already-approved reference clarifications in
  spec/source notes. T022/T023 and a new commit/push/deployment remain outside
  this authorization. Main agent owns edits; Sol handles bounded read-only
  font exploration/review because the preferred Luna is unavailable.
- **T021 complete; recall target failed (2026-11-18).** New evidence and full
  protocol: `specs/001-mvp-checker/holdout-validation.md`. First5 eligible of8
  private DOC inputs converted via LO24.2.7.2; originals/copies unchanged,
  no exact/near development duplicates, template/author limitations explicit.
  Core reference sealed11:39:23UTC, blind noncore supplement11:43:51UTC;
  first unchanged ordinary/laboratory_report run11:43:59–11:44:02UTC on
  product4c5bbab5, runtime977919d5…, YAML unchanged. Final reference canonical
  SHA6a050a9d… binds run and score. All112 automatic findings independently
  supported,0FP; core23TP/15FN =>60.5263% recall, below80%. Five R03 font
  violations got manual; ten semantic structural-style headings outside
  literal YAML got noR06finding. Known additional R09 manual miss is outside
  core recall.1475manual; no failed/unavailable rules. This is AI-assisted
  blinded OOXML research; no full human expert attestation, real unstyled
  document coverage, population accuracy, original-DOC fidelity or fix/Word
  testing is claimed.
  Read-only Sol review independently verified all112 property matches, hashes,
  chronology and arithmetic; no blocking findings. New scorer fails closed;
  25 synthetic cases, full required checks exit0: Ruff,92formatted,897pytest.
  README/evaluation distinguish developmental T014100% from T021 baseline.
  All documents, annotations and run artifacts remain ignored/private.
  No product/YAML/dependency changes, commit/push/newCI/publication or later
  task. Stop after reporting T021. User must authorize defect fixes or T022;
  this holdout becomes development data if used to fix its discovered gaps.
- **T021 reference clarifications (2026-11-18).** Before any checker run, user
  explicitly answered “Apply R06 to these structural headings” for the ten
  table-list/bibliography headings carrying the departmental structural style,
  despite titles outside the literal YAML list. User also answered “Times New
  Roman is required there” for ordinary Word runs declaring Cambria Math in
  holdout-01 paragraphs77–81. Apply both decisions to the independent reference;
  do not alter runtime rules/YAML to match them. Freeze the complete R01–R06
  reference before running the unchanged checker, then report actual misses.
  These are reference applicability decisions, not human attestation of every
  XML label or authorization to tune, commit, push, or begin T022.
- **Stage-3 accepted; T021 authorized (2026-11-18).** User answered
  "1. approve 2. did so" to accepting the demo checkpoint and placing new works
  in the private holdout inbox. Stage-3 confirmation is complete; begin only
  T021 independent validation. Author permission was already confirmed and must
  not be requested again. Inbox inventory found eight distinct OLE `.doc`
  inputs and no DOCX; offline conversion of private copies is necessary
  preparation, with originals preserved and conversion provenance explicit.
  Do not claim native DOC support or conversion fidelity. Before any checker
  run on these works, freeze current revision/ordinary mode, audit novelty
  against the prior development corpus, predeclare selection of up to five,
  and establish independent reference labels. Keep original/copy text, names,
  reports and annotation artifacts private; public notes may contain generic
  IDs and aggregate results only. No rule/YAML tuning, next task, new commit,
  push or publication is authorized by this approval. A Sol read-only workflow
  review substitutes for unavailable Luna, disclosed to user; it reads no
  private works or their checker output. Main agent owns edits and data.
- **Publication-record continuation (2026-11-18).** User's "continue" resumes
  the interrupted documentation commit/push and final CI verification. Source
  commit `384c52a` is already public with passing exact-revision CI; the hosted
  T018 workflow passed after reboot on 2026-11-17, as recorded below. Only
  README, memory, deployment evidence and the task checkpoint record remain
  to publish. Product code is unchanged. Do not interpret this resumption as
  authorization to skip checkpoint confirmation or start T021–T023.
- **Hosted T018 verified after reboot (2026-11-17).** User confirmed "Reboot
  finished". A fresh anonymous browser at20:48:12UTC completed the actual
  public workflow on source `384c52a42d9a404e71cedadaddcf4dfdc76b41db`:
  ordinary default/options, real10errors/9fixable/7manual, visible R03–R05
  and mode explanation, corrected HTML with only R08/0fixable/7manual, clicked
  saved DOCX identical to Blob, independent reopened check and preservation
  of original hash, text and non-main ZIP parts. Reset revokes the old Blob
  and restores ordinary mode. Output SHA matches the local T018 corrected copy.
  PASS: `tmp/t009a-hosted/hosted-browser-evidence.json`; the first failed run
  remains separately archived. Desktop screenshots inspected, 390px capture
  proves control presence only. Owned browsers/profiles closed/removed.
  No product code changed between failed and passing hosted runs. Reboot
  resolves the observation; cached Python imports remain an inferred cause.
  README now gives the exact reboot operation after sync, and the deployment
  report/task checkpoint evidence reflects the successful result. Publication
  follow-up changes documentation only. Exact-source CI passed as recorded
  below. The technical stage-3 evidence is ready, but user confirmation of
  that checkpoint is not inferred from earlier commit/push approval. Do not
  start T021–T023; holdout intake remains empty and needs new works.
  Read-only Sol review of the verifier, JSON/reference and source CI found no
  material evidence gap; final docs retain the initial failure and success.
  Host UI exposes no Git SHA: association to the pushed source is based on the
  configured deployment branch and observed behavior, not host checkout access.
- **Source pushed; hosted reboot pending (2026-11-17).** Approved source commit
  `384c52a42d9a404e71cedadaddcf4dfdc76b41db` is pushed to the existing deployment
  branch. Mandatory hook passed document guard, Ruff, 89-file formatting and
  872 tests. Exact-SHA GitHub CI run44172072703 succeeded at20:43:37UTC:
  https://github.com/Alkaness/oformleno/actions/runs/44172072703.
  Fresh anonymous public check saw ordinary as default and both mode options,
  but the actual upload returned the sanitized unreadable-upload error and no
  report. Archived as FAIL under `tmp/t009a-hosted/before-reboot/`; it must not
  count as a hosted pass. New UI plus the old-contract-like rejection suggests
  cached Python imports with fileWatcherType=none; this is an inference, not a
  direct server-state observation. Official Streamlit guidance supports reboot
  to clear app memory. No connected existing-Streamlit restart control was found
  through plugin discovery. User has an async request to reboot via their signed-in
  workspace. On confirmation, repeat the full anonymous T018 upload/download/
  preservation/reset check. Do not change working code or claim stage3 passed
  merely because the new control is visible. See `feedback-deployment-verification.md`.
- **Publication approved (2026-11-17).** User explicitly replied "i approve
  committing and pushing" to the concrete local T009a and T018–T020 changes
  and the proposed public-demo verification. Commit and push the reviewed
  source/documentation only to the existing `Alkaness/oformleno` deployment
  branch `001-mvp-checker`, allow the existing Streamlit deployment to update,
  inspect exact-revision GitHub CI and run the new T018 scenario anonymously.
  Generated DOCX/video/PDF and all private work remain ignored. This approval
  does not confirm a not-yet-observed hosted outcome or authorize T021–T023.
  Fetch confirms local and remote heads match before publication. Record real
  commit, CI and hosted results in `feedback-deployment-verification.md`.
- **Resumed verification complete (2026-11-17).** User said "continue" after
  the turn was interrupted during final T020 checks. All documentation edits
  had applied. Resumed Ruff and formatting checks for the benchmark passed,
  as did both JavaScript syntax checks, whitespace and the tracked-document
  guard. The earlier full check remains 872 passing tests; no unchanged suite
  rerun was needed. Publication review covers 32 changed source/documentation
  files, with no prohibited artifacts or detected credential patterns. Demo
  DOCX, video and benchmark evidence are present and ignored. Current branch is
  `001-mvp-checker`, origin is the intended `Alkaness/oformleno` repository.
  Nothing was committed, pushed or deployed. The holdout intake is still empty.
  Present the concrete local deliverables and request checkpoint/publication
  confirmation before updating the public app or starting T021–T023.
- **T020 complete; stage3 checkpoint pending (2026-11-17).** Rendered generated
  DOCX has exactly30pages via isolatedLibreOffice24.2.7.2 PDF+pdfinfo. Workload
  120Normalparagraphs/480runs/6tables,40528bytes. Seven realwebprocessing+HTML
  runs: first0.226865s,median0.221535s,max0.231455s,all<5s. All10rules invoked,
  noerrors/13manual,sourceunchanged. ExcludesPDF rendering/interpreterstartup/
  network/host/browser/fixes; do not generalize to all documents/cloud latency.
  README and `performance.md` updated, script `scripts/benchmark_check.py`.
  Initial run had wrongmanual7expectation; actual6tableuncertainties+7checklist
  are13. Corrected assertion, no rules/document alteration to fit results;
  separate final evidence `tmp/t020/verified/benchmark.json` records success.
  Solreview has no remainingfinding. Fullcheck exit0:Ruff,87formatted,872tests;
  final scriptassert clarification separately lint/format checked. No commit/
  push/newCI/deployment. T009a,T018,T019,T020 complete locally; publichoststill
  previousbuild. User must approve concrete publication/checkpoint continuation;
  then commit/push only to existing Alkaness/oformleno deploymentbranch and
  verify newT018 actualanonymousflow before claiming stage3checkpointpassed.
  T021–T023 queue remaining feedback but must wait at checkpoint. Authorpermission
  for holdoutconfirmed; ignoredprivate/t014b/inbox remains empty. Keep100%T014
  developmental results distinct from future independentvalidation. No outreach
  messages/new survey responses or secondruleset are authorized by this record.
- **T019 complete (2026-11-17).** Recorded actual loopback Streamlit backend
  with generated T018 input, real upload/counts10→1/manual7/copy download.
  Ignored artifact `tmp/t019/recorded/Оформлено_демо_60с.mp4`:60s,H264,1440×900,
  2fps,silent,default Ukrainian subtitle stream; also SRT and120sourceframes.
  All actions finish by52.003s; representative frames and an encoded44s frame
  were inspected. ffprobe and whole-video decode pass. Actual downloaded DOCX
  independently reopens with onlyR08/manual7; text/non-main ZIP parts and
  original hash are preserved. Evidence `recording-evidence.json`/`ffprobe.json`;
  reproducible recorder source and `backup-video.md` explain limits. Sol review
  recommendations on timing/download/video validation were satisfied; future
  recordings reject late actions. First sandbox browser-start FAIL is archived
  separately; approved host run passes. Owned browser/profile and local server
  cleaned/stopped. Node syntax passes; no Python change since872passed(T018).
  No cloud/Word/physical-device claim, publication,commit/push or new CI.
  T020 is current under feedback point4; stage3 checkpoint remains open.
- **T018 complete (2026-11-17).** Authorized by user's feedback order after
  T009a. `scripts/make_demo.py` creates a fully synthetic10-error DOCX plus
  corrected copy, before/after JSON/HTML and hash/count manifest in temp output.
  Normal/Calibri12/single-spacing is included. Independently reopened results:
  10errors/9fixable/7manual→1R08/0fixable/7manual, text/table XML and source
  preserved; existing artifacts cannot be overwritten. Actual artifacts are
  ignored in `tmp/t018/demo/`. `demo-script.md` supplies a60-second table with
  114spoken words, actual controls/counts, local requirement and honest EOM-only
  scope. No rehearsal/video/Word/independent-accuracy/hosted-scenario claim.
  Read-only Sol review of code/tests/scenario has no remaining findings.
  Full check exit0: Ruff,85files formatted,872tests passed. Document guard and
  whitespace pass. No commit/push/new CI/publication. T019 is current under
  feedback point4; stage3checkpoint stays open until hosted T018 scenario is
  actually verified and user confirms it.
- **T009a complete locally (2026-11-17).** Explicit ordinary/default Word
  paragraph mode implemented across body R03–R05, engine/model, copy fixer,
  CLI, web and JSON/HTML context. Web defaults ordinary by the user's choice;
  API/CLI default styles. Generated Normal/Calibri12/single-spacing source
  yields 3→0; seven manual checklist items remain. Preserved source bytes,
  exact excluded XML and non-main ZIP parts. Unknown roles/formatting, field
  results across paragraphs, structural and object exclusions stay guarded.
  32 added cases; final `sh scripts/check.sh` exit0: Ruff,81 formatted,870 passed.
  Read-only Luna exploration and two Sol review rounds have no open findings.
  Actual component/browser synthetic flow passes mode payload/reset, 5→1
  combined errors with residual R08/manual7, download bytes and Blob revocation.
  Real Streamlit AppTest separately passes ordinary 3→0 and upload cleanup.
  Native Figma supplement nodes546:7/546:24 were visually inspected; originals
  preserved. Evidence: `ordinary-text-mode-verification.md` and Figma handoff.
  Gate **OPEN25 (rounds used up)**, full responsive consistency43FAIL/24WARN,
  layout script error, synthetic perf0FAIL/0WARN and coverage limits are explicit.
  No student work accessed, YAML/quote/dependency change, commit/push or new CI.
  Hosted demo still runs the prior version. T018 is now the current authorized
  task under user's feedback order; do not overlap another task's edits.
- **Holdout intake (2026-11-17).** User confirms authors permitted the new
  works. No files supplied/inspected yet. Created ignored local intake folder
  `private/t014b/inbox/` and told user where to place the genuinely unseen3–5
  DOCX works. Existing ten-document development corpus cannot serve as holdout.
- **Feedback scope (2026-11-17).** User prioritized ordinary-text checking before
  demo preparation (T018/T019/T020), then independent unseen-document validation.
  Work one task at a time. Current authorized task is T009a, recorded in tasks.md:
  explicit ordinary/default Word paragraph mode for R03–R05, same-mode copy fixes,
  CLI/web/report context and generated-DOCX preservation/regression verification.
  User chose ordinary mode as the web default; keep API/CLI defaults compatible.
  Preserve the constitution's manual policy for unknown roles/formatting and
  structural exclusions. No YAML/quote changes, automatic M01 failure or claimed
  independent accuracy. Figma plugin connection is confirmed for this task.
  Remaining feedback is queued: grouped manual presentation; fresh 3–5 authorized
  unseen works with independent labels; survey corrections (24/67%, distrust13/24)
  and sample limits (IT14/24, second year17/24); honest single-EOM scope (second
  ruleset is outside current MVP); retain intentional public visibility. User's
  0.83-second/100-page observation is user-reported, not a completed T020 measurement.
  No later task started and no new commit/push/publication is authorized here.
- **Repository made public (2026-11-17).** User explicitly requested switching
  the repository to public and asked for the repository and website links to
  share for external review. This supersedes the previous private-repository
  default and is the decision permitted by constitution point 9. GitHub PATCH
  confirmed `visibility: public`, `private: false` for `Alkaness/oformleno`.
  Before the change, all reachable history was checked: 124 source/documentation
  blobs, with no prohibited documents/private artifact paths or detected
  credential patterns. No real student files were read or published.
  README, constitution, AGENTS, architecture notes and the current deployment
  record reflect the new visibility; historical private-state evidence remains
  historical. Links: https://github.com/Alkaness/oformleno and
  https://oformleno.streamlit.app/. No collaborator invitation or message to any
  third party was requested or sent. This is repository administration only;
  T018 and later implementation remain unauthorized.
- **T017 complete (2026-11-17).** The user
  supplied https://oformleno.streamlit.app/ and then confirmed public sharing.
  Fresh anonymous browser access and real cloud upload/report/download passed:
  synthetic R02+R08 yielded 2 errors/1 fixable/7 manual; the downloaded copy
  reopened with only R08, 0 fixable/7 manual, original hash/text/media preserved.
  The clicked download matched the Blob. Reset returned to upload but left its
  old Blob URL usable. This required repair within T017 before completion signoff.
  The JS renderer now owns an idempotent per-parent disposer, called on data
  updates and immediately on reset; stale unmount cleanup cannot clear new UI.
  The harness now models data updates without unmount and verifies repeat-render,
  reset revocation and stale cleanup. Taste foreground capture visibly reads
  FRONTEND: PASS. Independent Sol review found no remaining source/harness issue.
  Requirements now use `-e .` so Cloud source syncs do not leave installed package
  code/assets stale. Fresh clean install confirms 48 unchanged runtime versions,
  editable metadata/assets/YAML and no dev tools. No lock/rule/YAML change.
  Full checks passed Ruff, formatting 78 files and all 838 tests; JS syntax and
  whitespace passed. The README contains the actual URL. Detailed evidence:
  `specs/001-mvp-checker/streamlit-cloud-verification.md`.
  Repair commit `c3caa55ed0e5b273db54ccf0077ab0fc527d2786` was pushed to the
  existing private branch. Its required commit hook passed all 838 tests and
  79-file formatting; exact-head GitHub CI also passed:
  https://github.com/Alkaness/oformleno/actions/runs/44087294609.
  A fresh anonymous browser verified the actual repaired host at 13:00 UTC:
  upload, exact counts, clicked/saved/reopened DOCX, residual R08/manual7,
  source/content/media preservation, reset and failed fetch of the old Blob URL.
  `tmp/t017/hosted-browser-evidence.json` records PASS. A 390px screenshot checks
  upload-control presence only, not a mobile end-to-end or real-device test.
  All owned QA browsers/profiles were closed/removed; artifacts remain ignored.
  Original access failure and probe iframe-traversal failure are archived in
  ignored `tmp/t017/`; neither is a product pass. No student work was accessed.
  Independent read-only Sol review confirmed the final JSON and documentation
  support completion, with no remaining findings. T017 is checked. T018 and later
  work remain unauthorized; the stage-3 checkpoint includes T018 and is not yet
  confirmed. No product code changed after the verified repair commit.
- **T017 authorized (2026-11-12).** User chose “ok, let's use streamlit cloud”
  after comparing free hosts. Prepare and deploy the existing Streamlit demo to
  Community Cloud from the existing private `Alkaness/oformleno` repository,
  including the necessary source commit/push and README link. Keep source private;
  no later task or Figma changes are authorized. Account connection and deployment
  were completed by the user, who supplied https://oformleno.streamlit.app/.
  Hosted functional verification and the README link are complete as recorded
  above; the remaining stage-3 tasks were not authorized by this deployment.
- **T017 preparation verified (2026-11-12).** User confirmed signing in to
  Community Cloud and connecting private GitHub repository access. GitHub API
  independently confirms private `Alkaness/oformleno`, ADMIN access, default
  branch `001-mvp-checker`, and unchanged remote head `b515d4d`. No connected
  Streamlit deployment/browser tool was found by plugin discovery; the user
  must perform the Cloud deployment form, then provide the actual URL.
  Root `requirements.txt` installs `.` with 48 runtime constraints generated
  from the existing tested dev lock. No runtime version, rule or YAML change.
  Removed loopback-only server binding; README's local command explicitly
  preserves it. `.streamlit/secrets.toml` is ignored. README includes Cloud
  settings and actual platform US-hosting/analytics limits without promising
  local-device processing or disabling host telemetry.
  Fresh Python 3.12 non-editable install from a runtime-only source snapshot
  succeeded: 48 dependencies plus the package, no pytest/Ruff. Outside the source
  checkout, installed YAML/assets, synthetic DOCX 1→0 errors, corrected bytes,
  manual preservation, reset and actual AppTest entrypoint all passed. The
  expected bare-mode AppTest context warning appeared. Full `sh scripts/check.sh`:
  Ruff, 78-file formatting and 838 tests passed. Read-only Luna exploration and
  Sol review found no remaining source/config blocker. Main agent owns edits.
  Source commit `bac5efbbb63bdcafbbf3159e1a146ba3a8908a51` was pushed to the
  existing private deployment branch. It includes completed T004–T016 code and
  documentation needed by the app; all 88 staged files passed the document guard,
  private-directory/artifact/credential-pattern audit and whitespace check.
  The required commit hook also passed Ruff, formatting and all 838 tests.
  GitHub CI run https://github.com/Alkaness/oformleno/actions/runs/43315359929
  completed successfully for that exact SHA (verified 2026-11-13): environment
  install, document guard, Ruff, formatting and pytest all passed. GitHub's
  deployment list is still empty; it supplies no hosted URL. User received the exact Cloud deployment
  settings and was asked for the actual URL or build error. At that preparation
  signoff the live build, URL and hosted flow were pending; the subsequent T017
  completion is recorded above. T018 remains unauthorized. The worktree was clean immediately
  after the source push; this subsequent progress record is not yet committed.
- **T016 is complete (2026-11-12), authorized by "continue" after T015.**
  The local Streamlit demo implements Ukrainian upload, report, corrected-copy
  review/download and source disposal under the fixed EOM laboratory profile.
  Reports and a changed copy are prepared in the same processing request; original
  upload bytes and filenames are absent from retained app and serialized widget
  state. A v2 one-shot component avoids the English built-in uploader and its
  retained source-file manager. Full checks: Ruff, 77-file formatting and
  **838 pytest tests passed**. Real-browser FileReader/Blob/reset verification
  passed on generated inputs, separately from actual AppTest backend callbacks.
  Responsive and keyboard checks are recorded. Generic gate **FAIL 17**, framework
  JS/font performance budget failures, and a separate layout-script error remain
  explicitly documented in `web-demo-verification.md`; no pass is invented.
  T017 was subsequently authorized as recorded above. At T016 completion there
  was no publication, commit, push or CI.
- **T015 is complete (2026-11-12), authorized by "continue work".** Implemented
  the pure Ukrainian HTML renderer and CLI `check --format html` after completed
  T005/T014a and the stage-2 checkpoint. Counts, rule groups, evidence/provenance,
  applicable manual checklist and incomplete states are tested. Full checks:
  Ruff, 71-file formatting and **806 pytest tests passed**. Read-only Luna
  exploration and Sol review followed the standing workflow; the main agent made
  every edit. Browser basics/performance passed; the generic landing-page gate
  remains **FAIL 72**, fully recorded in `html-report-verification.md` under the
  project-specific report adaptation. No upstream gate pass is claimed.
  User subsequently authorized T016, completed above. No publication.
- **Tool choices reaffirmed (2026-11-12).** Use Codex for project work and the
  existing local TalkToFigma MCP at `/home/eugen/claude-talk-to-figma-mcp` for
  Figma. Do not ask user to choose tools or Figma connectors again. This applies
  to the main agent and sub-agents and supersedes any older tool-choice prompts
  in project instructions, skills or historical memory. Clarified `AGENTS.md`
  and the AI setup guide and marked two obsolete memory instructions as
  superseded. The startup reminder and configured MCP already use these choices;
  their files were left unchanged. Task scope and checkpoints still apply.
- **Standing mixed-model orchestration approved (2026-11-12).** User said
  "ok i approve your recomended workflow, can you make it a project rules?"
  Added the policy to `AGENTS.md` and summarized it in `tools/ai/README.md`.
  For substantial, already authorized work, prefer GPT-6.1 Sol as coordinator/
  implementer, GPT-6 Luna for focused exploration, and GPT-6.1 Sol for independent
  review. The main agent owns edits, integration and final verification;
  exploration/review sub-agents do not edit files or Figma. Use one Figma writer.
  Delegate independent parts of the same task without asking again; small tasks
  may stay with one agent. Respect available models/concurrency and disclose any
  model substitution. This supersedes older delegation holds, not task boundaries,
  privacy requirements or checkpoints. That request authorized the project-rule
  update only; user subsequently authorized T015, as recorded above.
- **Device mockups approved (2026-11-12).** User replied "ok, i like it" after
  delivery of the five Figma device mockup boards. Record this as approval of the
  device presentations. Keep the original designs and approved mockups intact.
  This review does not by itself authorize T015/T016 implementation or publication.
- **T014a device mockup clarification is complete (2026-11-12).** User clarified
  that the existing Figma pages are interface designs and should be left intact;
  add device presentations showing the service on iPhone, iPad and Mac. Five boards
  are complete in a separate named Figma section; the file's three-page limit
  prevented a fourth page. Original designs are unchanged. User approved the
  device mockups as recorded above. The later T015 authorization is separate;
  T016 implementation and publication remain unauthorized.
- **Latest instruction, 2026-11-11:** use **Codex by default** and stop asking
  which tool to use. This replaces the earlier per-task tool-choice policy and
  constitution point 10. Keep task boundaries and checkpoint confirmations.
  Earlier tool-choice approvals below are historical evidence, not active policy.
- **Previous authorized task T014a is complete (2026-11-12).** User replied "approve"
  after the Figma mockup scope was described. Scope covered the upload/report/
  corrected-copy flow and landing page with pricing in Figma, using the installed
  Taste skill and maintained Oformleno Figma skill through the selected local MCP.
  Responsive states, components, visual verification and actual file/node links
  are complete; see `specs/001-mvp-checker/figma-design.md`.
  T014 is complete. T015 was subsequently authorized and completed above.
  T016 and website publishing remain unauthorized. No invented approved prices
  or real student content in design previews.
- **T014a user decisions (2026-11-12):** use the supplied Figma file
  `UscSNH67vwwxTFoaTj2f1h`; pricing must say “Ціни ще не оголошено”. User then
  requested removal of “КАФЕДРА ЕОМ · 2026” from the landing hero. Removed at all
  four widths. Keep factual EOM coverage in the checker and scope explanations.
- **T014 is complete; the stage-2 reviews are confirmed (2026-11-12).** User
  confirmed the requested Word and missed-body-formatting reviews after approving
  both. Record these as user attestation, not an automated Word observation or
  per-paragraph property measurements. Final precision 57/57 and core recall
  40/40 on this corpus; Word 10/10 user-confirmed and LibreOffice 10/10 tested.
  User subsequently authorized T014a, as recorded above.
- **T014 authorization history:** on 2026-11-11 user said "go on to work"
  after the completed setup. Resume the first unfinished task: evaluate the ten
  private EOM reports, keep manual checks separate, and prepare stage-2 evidence.
  T002/T003 are complete. Stop at the stage-2 checkpoint; T014a and delegation
  remain unauthorized. Independent reference labels and actual Word opening
  must not be inferred from checker output or LibreOffice conversion.
- **Scope extension, 2026-11-11:** user answered "yes you may" to fixing the
  two defects found by the first T014 evaluation and rerunning it. Authorized
  changes: keep program-code roles out of body-only R03–R05, and retain reliable
  structural-heading violations despite unrelated field boundary markers.
  Include focused generated-DOCX regressions, fixer preservation checks and
  another private ten-report evaluation. Preserve the baseline evidence.
  No next-stage design, delegation, publication or Word-validation claims.
- **Review confirmation, 2026-11-12:** user replied "1. approve 2. approve" to the
  two requested reviews (ten corrected copies in Word, and missed body-formatting
  errors in the originals). After the specific factual-result question, user
  replied "yep i revieved" and asked whether Figma mockups already existed.
  Accept this as confirming both requested review outcomes: Word without repair
  warnings and no additional missed body-formatting errors. No extra confirmation
  is needed for those same reviews. Preserve user provenance and do not invent
  Word version or per-element observations. No next-stage work was performed.
- **Previous authorized work was design/AI setup (complete):** install
  `Leonxlnx/taste-skill` using the requested npx installer; apply it to all design;
  analyze `/home/eugen/claude-talk-to-figma-mcp` and create an Oformleno skill for
  fresh-session setup/connection/editing/verification. T014 was held during setup.
  T014a mockup creation is also not part of this setup request. No delegation.
  Both design skills are installed/discovered; the selected MCP is configured
  and read-only live connectivity is verified. See the setup evidence below.
- User authorized **Codex for T001 and AI setup**. **T001 is complete**.
- On 2026-11-10, user approved switching the MVP from AFM to EOM requirements
  and said the executor could choose the tool for that update. Codex was chosen.
  This authorized **T003**, including the specification,
  plan, task descriptions, active ruleset, source review, and related references.
  **T003 is complete**. Its approval does not authorize other tasks.
- User subsequently instructed using the supplied laboratory report for numbering
  and the other previously ambiguous template details. This extends the current
  T003 approval; no additional template or source-revision confirmation was needed
  for this chosen MVP profile. Keep written requirements for unrelated properties,
  including justified structural headings, rather than copying every sample setting.
- **User explicitly authorized Codex for T002 on 2026-11-10. T002 is complete.**
  User supplied their own reports in nine folders and approved selecting reports
  and preparing anonymized copies while preserving originals. This
  authorization applied to T002 only.
- **User authorized Codex for T004 (loader), continued after an interruption,
  and T004 is complete.**
- **User authorized Codex for T005 by answering yes to the tool choice and then
  continued after an interruption. T005 is complete.**
- **User explicitly authorized Codex for T006. T006 is complete.** Approval was
  preserved through interruptions and the user's continuation.
- **User authorized Codex for T007 on 2026-11-11** by saying "go on with codex"
  after the T007 tool-choice question. **T007 is complete.**
- **User authorized Codex for T008 on 2026-11-11** by saying "procced, use codex"
  after the T008 tool-choice question. **T008 is complete.**
- **User authorized continuing with Codex for T009 on 2026-11-11** by replying
  "procced" to the T009 tool-choice question. Interpreted as continuing with the
  current tool, Codex. **T009 is complete.** Stage-1 checkpoint evidence is
  recorded below. User subsequently confirmed it; see T010 authorization.
- **User confirmed the stage-1 checkpoint and authorized Codex for T010** by
  replying "yep, approve codex" on 2026-11-11. **T010 is complete.** No later
  task was authorized at completion; the stage-1 checkpoint is already confirmed.
- **User authorized Codex for T011** on 2026-11-11 by saying
  "procceed with the codex" after the T011 tool-choice question. **T011 is
  complete.**
- **User authorized Codex for T012** on 2026-11-11 by saying "use codex and
  continue" after the T012 tool-choice question. **T012 is complete:** R07/R10
  checks for page breaks and page-number headers, with manual uncertainty.
  These rules have no autofix; no later task or delegation is authorized.
- **User authorized Codex for T013** on 2026-11-11 by saying
  "continue work, use codex for that". Caption rules R08/R09 and generated-DOCX
  tests are **complete**. T014 and delegation are not authorized.
- User clarified that these are versions of the same assignments: the latest
  versions were teacher-approved, earlier versions contain mistakes. Teacher
  approval does not establish ideal formatting. Count one independent assignment
  per folder, and use earlier versions only as supplementary error cases.
- User supplied a tenth report from another author and explicitly confirmed that
  author's permission for testing and anonymization. The original was legacy `.doc`;
  offline conversion to a private `.docx` copy is part of T002 preparation, not
  authorization to add legacy `.doc` input support to the product.
- GitHub target: `Alkaness/oformleno`, **Private**, accessible only to user.
  Do not invite collaborators; this refines the original T001 requirements.
- Design and mockups: Figma through `/home/eugen/claude-talk-to-figma-mcp`.
  Begin design only after separate authorization for T014a.
- Refer to the decision maker as `user`. Conversation and AI-only instructions,
  skills, hooks, and memory are English. Product interfaces, reports, and error
  messages remain Ukrainian.

## Session access

- The workspace sandbox protects `.git`, `.agents`, and `.codex`.
  User resumed Codex with on-request approvals. Request escalation for Git
  metadata writes and required GitHub/network commands.
- GitHub access works in approved commands. Codex verified the repository is
  private, collaborators list contains only `Alkaness`, and no invitations are pending.
- `origin` points to `https://github.com/Alkaness/oformleno.git`. The local branch
  `001-mvp-checker` tracks `origin/001-mvp-checker`.

## T001 completion evidence (2026-11-10)

- Scaffold commit: `b87c55694bf96e605d378f9ea1b427d20c344da1`, pushed to GitHub.
- CI: https://github.com/Alkaness/oformleno/actions/runs/42828269775 — success.
  Every step passed, including dependency installation, document guard, and checks.
- The installed Git hook ran successfully during the commit: Ruff, formatting,
  and **6 pytest tests** passed. No student documents or local secrets were committed.
- T001–T016 are checked in `tasks.md`. T003 followed the user-approved
  source/profile change; T002 completion evidence is recorded below. All later
  tasks remain unchecked. First unfinished task is T017; it is not yet authorized.
  T014a device mockups were approved. Use Codex by default.
  The stage-1 checkpoint was confirmed when user
  authorized T010; the stage-2 reviews were confirmed as recorded above.

## T003: EOM requirements update (2026-11-10)

- Active profile: `rulesets/lpnu-eom-styles-2026.yaml`. The AFM file is retained
  unchanged as an inactive reference, following the data-driven ruleset principle.
- Sources are the two EOM `.doc` files user supplied from Downloads. Filenames,
  SHA-256 hashes, source locations, applicability, and recorded clarifications are in
  `specs/001-mvp-checker/eom-source-review.md`. LibreOffice temporary text exports
  were used for inspection; source documents were not edited or added to Git.
- Scope includes general EOM formatting for laboratory reports. The 60–100 full
  page requirement applies only to qualification theses, not laboratory reports.
- R01–R10 describe the MVP checks. M01–M08 are an explicit manual checklist;
  passing the automatic checks does not establish full EOM compliance.
- Confirmed changes include 25 mm left margin, justified/bold structural headings,
  12 pt figure captions and table cells, and 12 pt page numbers. Unsupported AFM
  punctuation assumptions are not carried over. Uncertain roles, formatting,
  fields, or layout yield manual.
- The guide references old departmental samples that were not supplied. They are
  optional now that user selected the supplied report for the ambiguous details.
  Previously treating their absence as a prerequisite was too strict.
- Sample conventions: figure captions below drawings; table captions combine
  number and title above the table, in the table-title style. Both use chapter.ordinal
  numbers, STYLEREF heading level 1 plus separate SEQ counters (figure/table),
  Arabic numbers, reset at heading level 1. Body indent is a 12.5 mm first-line
  indent; header/footer distances are 12.5 mm from page edges. Structural parts
  begin on a new page. `parameter_sources` identifies these user-selected details.
- R09 now uses the combined table-caption layout rather than additionally requiring
  a separate right-aligned table number. Typography follows the written table-title
  style. This is a recorded profile choice, not a rewritten departmental quote.
- M02 and M07 remain manual because their automation is outside R01–R10, although
  their expected values are resolved. Runtime uncertainty always remains manual.
- T003 added no loader, engine, rule implementation, or dependencies. At that
  time, later implementation tasks required their own tool choice. That policy
  was withdrawn on 2026-11-11; use the standing choices above without asking.
- Verification: the new YAML parses; finding IDs and source references are valid.
  All 21 quotations match the reference exports after whitespace normalization;
  both guideline SHA-256 hashes still match. Sample parameter checks matched all
  28 figure captions and 32 table captions, including field numbering and placement,
  plus first-line indent, page breaks, and header/footer distances. All three
  original documents remained byte-for-byte unchanged. `sh scripts/check.sh` passed Ruff,
  formatting, and **6 pytest tests** on Python 3.12.3. No new tests were needed
  for this requirements-only update. No commit/push or new GitHub CI run was made.
- Inspected one user-provided student report as a T003 reference.
  It defines 41 EOM styles and has A4/25 mm left/15 mm right/20 mm top-bottom
  page settings. The body style inherits a 709-twip first-line indent; this is
  sample evidence subsequently adopted by user's explicit instruction.
  The structural-heading style has pageBreakBefore but inherits centered
  alignment, with no paragraph overrides in its six uses; this differs from the
  supplied styles table's justified alignment. Keep the written requirements.
  The report cannot establish that the missing departmental templates match it;
  matching those unknown files is not required for this selected profile.
  Read-only inspection preserved its hash. No document text, personal filename,
  student document, or extract was recorded in Git. T002 subsequently started;
  its current state is recorded below.
- **T003 completed** for the selected profile. Manual checks remain part of the
  defined MVP scope, not unresolved requests for another template. Implementation
  had not started at that point; T004 is recorded separately below.

## T002: private evaluation corpus (2026-11-10)

- **Complete: 10/10 independent works prepared and verified.** User supplied nine
  assignment folders with revisions and one additional author's report, with that
  author's consent confirmed.
  Selected the highest explicit version per folder; revisions do not count as
  additional independent works. The added report has a distinct body fingerprint.
- Private copies: `private/t002/corpus/report-01.docx` through `report-10.docx`.
  The directory is ignored by Git, mode 0700; files and manifest are mode 0600.
  No student documents, including anonymized copies, may be committed.
- Permission comes from user's authorization to process their own supplied reports
  and explicit confirmation of the additional author's consent. Student text and
  personal source names were never printed or written to tracked files.
- Surnames inferred from source names and title-block person patterns were redacted
  throughout XML, including split runs, headers, and metadata. Creator/editor and
  comment/revision author metadata were sanitized; previews and external template
  references were removed. Images remain byte-for-byte unchanged; pixel contents
  were not OCR-reviewed. Do not claim comprehensive visual de-identification.
- Every original hash remained unchanged. All copies preserve paragraph/run/table/
  section formatting and structural counts, fields and media, and reopen using
  python-docx. Selected documents have distinct text fingerprints. A synthetic
  round trip checked split-run name redaction and preservation of formatted runs
  and tables before processing real works.
- Report 10 was converted from a private temporary `.doc` working copy using
  LibreOffice, then anonymized. It retains 41 EOM styles. Its formatting/media
  preservation was verified against the converted `.docx`, not the binary `.doc`;
  visual equivalence of conversion is unverified. The private manifest identifies
  this baseline and conversion for T014. Temporary unredacted copies/profile were
  deleted. The legacy original remains byte-for-byte unchanged.
- Local manifest contains neutral IDs, hashes, selection indices, and verification
  counts without personal source names or document text. Source folders stay on
  the user-provided external volume. The one-off preparation script is in /tmp,
  not a checker implementation or a new tracked dependency.
- Human-readable status and verification: `specs/001-mvp-checker/test-corpus.md`.
- Preparation checks confirmed 10 private copies, 78 surname replacements,
  86 media files preserved byte-for-byte relative to baseline DOCX, matching original/copy hashes, permissions,
  Git exclusion, document guard, and documentation links. `sh scripts/check.sh`
  passed Ruff, formatting, and **6 pytest tests**. No commit, push, or new CI run.
- Final independent verification passed for all ten originals/copies, distinct
  report bodies, readable packages, author metadata redaction, permissions, Git
  exclusion, and documentation links. Ruff, formatting, and **6 pytest tests**
  passed. T002 is checked; no commit, push, or new GitHub CI run was made.
- T002 is complete. User subsequently selected Codex for T004; see below.

## T004: document loader

- **Complete**, using Codex, explicitly chosen by user and preserved after the
  interrupted turn. Scope was FR-001: DOCX loading, 20 MB input limit, and explained
  rejection of unsupported formats, with generated-document pytest coverage.
- API: `load_document(path)` and `load_document_bytes(content, filename=...)`.
  Return an in-memory python-docx Document; T006 will wrap it in DocumentModel.
  No future model, engine, CLI, or rule implementation is part of T004.
- The limit is 20 * 1024 * 1024 bytes, inclusive, consistent with corpus preparation.
  Path loading uses a bounded read, closes the source, and makes no disk copy.
  In-memory loading creates no temporary files. Originals are never deleted.
- Errors are fixed Ukrainian messages without document text or personal filenames.
  No dependency changes are needed.
- Implemented `src/oformleno/loader.py` and 37 generated-document tests in
  `tests/test_loader.py`: both APIs, uppercase extension, exact 20 MB acceptance,
  one-byte-over rejection, wrong extensions, corrupted/mislabelled packages,
  missing Word body, read failures, source preservation, and error privacy.
- All ten private corpus reports loaded without changing their stored hashes;
  no document text or personal filenames were printed. This was a loader smoke
  check, not the rule-accuracy evaluation T014.
- Final `sh scripts/check.sh`: Ruff and formatting passed; **43 pytest tests passed**
  on Python 3.12.3. API notes and the byte-limit interpretation are in plan.md
  and README.md. T004 is checked. No commit, push, or new GitHub CI run was made.
- T004 is complete. User subsequently selected Codex for T005; see below.

## T005: reports, YAML validation, JSON CLI

- **Complete using Codex.** Dependencies T001 and T004 were complete; existing
  approval was preserved after the interrupted turn.
- Scope: Finding/Report and engine infrastructure, validated YAML loading for the
  EOM profile, JSON output and `oformleno check`, plus the applicable manual list.
  Concrete rule implementations remain their separate future tasks.
- Empty checker registration must produce explicit manual findings for unavailable
  automatic rules, never an all-clear report. Unknown work type must not apply the
  thesis page-count requirement as an error to a laboratory report.
- Add pydantic, PyYAML, and Typer and regenerate the declared lock together.
  CLI help and errors must be Ukrainian; stdout for check is JSON, and failures
  must not leak document text or personal input filenames.
- Implemented `ruleset.py` (Pydantic schemas, safe YAML loading, IDs/paths and source
  reference integrity), `engine.py` (Finding/Location/Report, checker registration,
  manual applicability, deterministic counts and sanitized checker failures), and
  `cli.py` (localized help, JSON stdout/stderr, document-type option and exit codes).
- Console entry point is `oformleno.cli:main`. Built-in YAML files are included in
  wheels under share/oformleno/rulesets; editable installs read the checkout data.
  Wheel contents and the Private classifier were verified; no student documents
  or private corpus are packaged. The installed entry point works outside repo cwd.
- Locked new dependencies: pydantic 2.14.3, PyYAML 6.0.3, Typer 0.29.0 and their
  transitives. The runtime was synced from the hash lock and package installed
  editable per README. Fixed a TOML table-placement error caught during the first
  install; the retry succeeded. No publication, commit, or push occurred.
- Current concrete checker registry is empty. R01–R10 are explicit manual findings
  until implemented in their tasks. EOM laboratory reports have 17 manual findings;
  unknown work type or qualification thesis has 18, including applicable/uncertain
  M06. A manual verdict is never fixable or counted as a detected error.
- Exit codes: 0 completed with no errors/manual findings (warnings allowed),
  1 errors found, 2 invalid input, 3 manual/incomplete checking. No false all-clear.
- Verification completed before the interruption: 64 new targeted tests passed;
  `sh scripts/check.sh` passed Ruff, formatting, and **107 pytest tests** on
  Python 3.12.3. The CLI ran on all ten private corpus inputs from outside the
  checkout: JSON parsed, incomplete-check exit 3 and counts were correct, input
  hashes unchanged. Report bodies and document text were not printed.
- Packaging/entry-point metadata, Private classifier, documentation links, source
  provenance, and document guard were checked. This was not T014 accuracy testing.
  T005 is checked; no commit, push, or new GitHub CI run was made.
- At T005 completion, T006 (effective formatting model and inheritance tests)
  was next. User subsequently authorized Codex; see below. The former instruction
  to ask about tools is superseded by the standing choices above.

## T006: effective formatting model (2026-11-11)

- **Complete using Codex.** Scope: DocumentModel, effective run fonts,
  font sizes and paragraph line spacing, and at least six saved/reopened DOCX
  inheritance cases. No concrete formatting rules or fixes are part of T006.
- Verify behavior against primary Open XML documentation and installed python-docx
  source. Preserve literal source parameters; unresolved values carry Ukrainian
  manual-review reasons rather than guessed application defaults.
- Include character-style inheritance, separate ASCII/hAnsi slots, docDefaults,
  theme font references, missing/cyclic styles and distinct multiple/exact/minimum
  line-spacing representations. Model methods must not create missing style parts
  or mutate source XML. Recreate the model after editing its underlying document.
- Implemented `src/oformleno/model.py`: `Resolution` carries a known value/source
  or a fixed Ukrainian manual-review reason. Font slots are independent, theme
  references resolve at their own hierarchy level, and explicit complex-script
  overrides select cs/szCs. Missing fonts do not guess application defaults.
  Paragraph-mark rPr does not format run text; missing default styles do not
  trigger python-docx's style-part creation. Unsupported stories (including
  headers), table/numbering fallthrough, revisions, script selection, broken
  styles and conflicting font choices remain unresolved rather than false errors.
- `LineSpacing` keeps multiple (lines), exact and at_least (points) distinct.
  Half-points and twips are converted without rounding. Paragraph before/after
  spacing alone inherits line spacing; a missing lineRule with a line defaults to
  auto. An orphan lineRule is conservatively unresolved. No layout is performed.
- RuleEngine accepts raw documents or existing models and passes the same
  DocumentModel to checkers. No concrete rules or fixes were implemented.
  API, sources and limitations are documented in README.md and plan.md.
- Verification: 50 new generated-document model tests and two engine integration
  tests. The six required inheritance variants save/reopen real DOCX packages:
  direct, character style, paragraph style, base style, docDefaults and theme.
  Additional checks cover units, precedence, uncertainty, traversal and read-only
  behavior. `sh scripts/check.sh` passed Ruff, formatting and **159 pytest tests**
  on Python 3.12.3. No new dependencies or lock changes were needed for T006.
- All 10 private corpus copies were processed read-only: 2117 main-story
  paragraphs and 13296 runs, with all file hashes and loaded package part bytes
  unchanged. All paragraph spacings resolved; 582 runs remained unresolved for
  script selection/size, which is manual uncertainty, not an error verdict.
  Engine JSON contract remained incomplete/manual with 17 findings per lab report.
  No document text or personal filenames were printed. This is not T014 accuracy
  evaluation. No commit, push, publication or new GitHub CI run was made.
- T006 is checked. User subsequently authorized Codex for T007; see below.

## T007: synthetic EOM fixture generator (2026-11-11)

- **Complete using Codex.** Authorization applies to T007 only. No concrete
  rules, fixes, product behavior changes or new dependencies are part of this task.
- Added `tests/fixtures/make_fixtures.py`, the session-scoped `eom_fixtures`
  pytest fixture and `tests/test_fixtures.py`. The standalone generator works
  outside checkout with the installed package; by default it creates a new
  temporary directory and prints its location. Existing case files or the
  manifest prevent generation before any such files are replaced.
- The 20 cases include good.docx, one bad_rNN.docx for each of R01–R10,
  three additional valid cases, three additional failure cases and three
  manual cases. Expected automatic-rule errors/manual findings are explicit
  in manifest.json; applicable M01–M08 are separate, even for good.docx.
- Baseline formatting comes from the active YAML, with inherited body fonts,
  sizes and spacing, inherited structural-heading caps/bold/page breaks,
  two automatically numbered Heading 1 chapters and separate figure/table
  STYLEREF/SEQ counters resetting at each chapter. Each chapter has multiple
  caption types; chapter 1 has two figures before its tables, exposing shared
  counter mistakes. Caption placement and 12 pt figure captions/table cells
  are explicit. Images are original tiny PNGs generated in memory from code.
- Additional cases cover explicit page breaks, a new-page section with linked
  ordinary/even headers, simple fields, hAnsi-only font errors, exact 21 pt
  spacing, a nonempty first-page header, an unproven paragraph role, a missing
  character style and unparseable caption switches with plausible cached values.
  Field semantics were checked against primary Microsoft documentation; selected
  sample conventions and sequence names stay as recorded in YAML.
- Verification: **43 new tests passed**, including saved/reopened packages,
  geometry, effective formatting, all caption fields/caches, real numbering
  definitions, headers, valid 12 pt exceptions and all manual scenarios.
  After resetting each canonical bad_rNN's intended property, canonicalized
  package parts match good.docx; tests catch secondary document mutations.
  All packages have three tables and three inline images, sanitized author
  metadata, well-formed XML, valid ZIP contents and no external relationships.
  Generation refuses to overwrite existing files and works outside checkout.
- Final `sh scripts/check.sh`: Ruff and formatting passed; **202 pytest tests
  passed** on Python 3.12.3. README and plan document generation and the manifest.
  No student documents were read or generated DOCX added to Git. No lock changes,
  commit, push, publication or new GitHub CI run occurred.
- These are structural/model checks of fixtures, not automatic-rule accuracy,
  Word/LibreOffice rendering or the T014 real-work evaluation. Rule implementations
  remain absent; the stage-1 margin-error CLI checkpoint follows T008/T009.
  T007 is checked. User subsequently authorized Codex for T008; see below.

## T008: page-size and margin checks (2026-11-11)

- **Complete using Codex.** Scope is R01/R02, their registration, generated-DOCX
  tests and CLI integration. No rule beyond R02 or automatic fix was implemented.
- Added separate `PageSizeChecker` and `MarginsChecker` files under
  `src/oformleno/rules/`, with shared read-only geometry helpers. `RuleEngine()`
  uses these built-ins by default; an explicit mapping fully replaces them,
  including `RuleEngine({})` for an empty registry. Existing orchestration tests
  now request empty registries explicitly where that is their intended scenario.
- R01 reads each section's declared dimensions, swaps expected axes for landscape
  and reports the section's actual/expected width_mm and height_mm. R02 reports
  each noncompliant edge separately, using e.g. `actual: {left_mm: 20.0025}` and
  `expected: {left_mm: 25}`. All findings use section indexes starting at 1;
  no rendered page number or document excerpt is invented. The engine attaches
  the unchanged YAML quotations and provenance. Messages are Ukrainian.
- Parameters and tolerance come from YAML. Comparisons use integer EMU and
  Decimal millimetres before display rounding, with inclusive tolerance limits.
  Missing/duplicate/invalid properties, unsupported section topology or tracked
  section changes produce manual findings. Missing geometry is not copied from
  a neighboring section or guessed from application defaults. One unknown edge
  does not suppress another known mismatch; a manual section does not suppress
  later sections. Mirror/bookfold layouts, nonzero gutters or unsupported layout
  direction require manual R02 review. Missing settings parts are not created.
- The rules inspect declared geometry, without Word layout or printer rendering.
  Orientation/unit semantics were checked against installed python-docx source
  and primary python-docx/Microsoft documentation linked in plan.md.
- `fixable` stays false until T010 supplies actual fixes; YAML `autofix: true`
  remains unchanged. R03–R10 remain explicit manual/unavailable findings.
  A valid EOM laboratory report now has 15 manual findings; unknown work type
  or a qualification thesis has 16. Error-free incomplete checks exit 3.
- Verification: **90 new R01/R02 tests plus one new CLI acceptance test**.
  The **128 targeted/integration tests passed**. Coverage includes all 20 T007
  cases, every margin/section, landscape dimensions, exact and default tolerance
  boundaries, data-driven parameters, missing/ambiguous values, revisions,
  unsupported layouts, explicit empty registry, deterministic reports and
  byte-for-byte preservation of original files and loaded package parts.
- Final `sh scripts/check.sh`: Ruff and formatting passed; **293 pytest tests
  passed** on Python 3.12.3. Document guard and diff whitespace checks passed.
  The installed CLI, run outside checkout on a freshly generated bad_r02.docx,
  exited 1, checked R01/R02 and reported one R02 error in section 1:
  actual left_mm 20.0025 (DOCX twip quantization), expected 25, message
  `Ліве поле секції 1: 20.00 мм; потрібно 25 мм.` The file hash stayed unchanged.
  Generated smoke files were deleted with their temporary directory.
- README/plan/task status updated. No YAML, dependencies or lock changes, student
  document reads, committed DOCX, commit, push, publication or new GitHub CI run.
  This is not T014 real-work accuracy evaluation. T008 is checked. User
  subsequently authorized continuing with Codex for T009; see below.

## T009: body font, size and line-spacing checks (2026-11-11)

- **Complete using Codex.** User replied "procced" to the task's tool-choice
  question; interpreted as continuing with Codex. Scope is R03/R04/R05 and their
  generated-DOCX coverage/integration. No automatic fixes or later rules.
- Added separate rule files and `_body_text.py`, registered by default beside
  R01/R02. `DocumentModel.paragraph_style_chain()` provides read-only style
  metadata with a Resolution/manual reason, preserving existing formatting APIs.
- Known body roles use `ЕОМ: Основний`, built-in `Body Text` or derived styles,
  independent of typography. Optional per-rule `body_styles` allows another
  guideline's body-style names through data without changing code. The active
  YAML, its values and source quotations were not edited. Arbitrary `ЕОМ:` names
  and `Normal` alone do not establish body role. Known headings/captions (including
  derived styles), tables and headers are excluded. Conflicting structural names,
  heading metadata, numbering or structural fields and unknown styles remain manual.
- R03 checks the used slots selected by the model, compares names case-insensitively
  and reports sorted offending fonts. R04 keeps exact half-point values, including
  explicit complex-script szCs selection. R05 compares kind and multiplier, never
  equating 21 points (exact/minimum) with 1.5 lines. Expected values come from YAML;
  unavailable or invalid inheritance produces manual rather than a guessed value.
- Findings aggregate violations by paragraph with a 1-based main-story paragraph
  index and up to 50 characters. Empty main-story paragraphs count toward indexes;
  table cells/nested textboxes do not. Hyperlink/field-result runs are included.
  Purely empty/image-only paragraphs do not establish body role. A known bad run
  and an independently unresolved run yield both error and manual findings.
  Sources/quotes come from the engine. All findings remain fixable false until T010.
- Verification: **92 new rule tests plus three CLI tests**; **214 targeted and
  integration tests passed**. Tests cover every T007 case and its expected automatic
  manual/error outcomes, font inheritance from direct/character/paragraph/base/
  docDefaults/theme layers, font slots, half-points, spacing types and inheritance,
  legitimate 12 pt exceptions, roles/derived styles, content controls/hyperlinks,
  complex-script overrides, missing/corrupt parts/values, unchanged source bytes
  and package parts, deterministic reports and no document text in logs.
- Final `sh scripts/check.sh`: Ruff and formatting passed; **388 pytest tests
  passed** on Python 3.12.3. Document guard and whitespace checks passed. No
  dependency/lock changes, student-document reads, commit, push, publication or
  new GitHub CI run. This is not T014 real-work accuracy evaluation.
- Installed CLI outside checkout: good.docx exited 3 with zero errors and 13
  manual findings (unknown work type). bad_r03/bad_r04/bad_r05 each exited 1 with
  exactly its intended error at paragraph 1 and a 40-character synthetic excerpt.
  Calibri vs Times New Roman, 12 vs 14 pt, and 1 vs 1.5 lines were reported.
  R06–R10 remain unavailable; good laboratory examples have 12 manual findings,
  other uncertainties add separate findings. Every input hash stayed unchanged;
  the smoke directory was removed on exit. README/plan/task status updated.
- **Stage-1 checkpoint evidence:** installed CLI on bad_r02.docx, outside checkout,
  checked R01–R05, exited 1 and produced exactly one R02 error in section 1:
  actual left_mm 20.0025 (DOCX twips), expected 25; message
  `Ліве поле секції 1: 20.00 мм; потрібно 25 мм.` Original hash unchanged.
  User subsequently confirmed this checkpoint and selected Codex for T010;
  see below. No further checkpoint confirmation is needed for this completed gate.

## T010: new-copy fixes for R01–R05 (2026-11-11)

- **Complete using Codex.** User explicitly confirmed the stage-1 checkpoint and
  chose Codex by saying "yep, approve codex". Scope is R01–R05 fixes in a separate
  copy, before/after rechecking, content/original preservation and a usable CLI.
  No R06 implementation, web interface or real-work accuracy evaluation.
- Added `fixer.py` with `fix_document_bytes(content, ruleset, filename=...,
  document_type=...)`, `fix_document(source, destination, ruleset, ...)` and
  `FixResult(document_bytes, before, after, applied_rules)`. Result repr hides bytes
  and report contents. Byte processing uses memory only. File processing uses a
  bounded input read and publishes a verified new file with private permissions
  through an exclusive hardlink from an adjacent staged file; existing files,
  source aliases/hardlinks/symlinks and late collisions cannot be overwritten.
  Destination filesystems must support this exclusive-link operation. Staged files
  are removed after publication/failure; errors are fixed Ukrainian messages.
- Each R01–R05 class now has a fix method and advertises fixability only when
  permitted by YAML and representable in DOCX. Page dimensions/margins must round
  to twips within tolerance, sizes to half-points, spacing to 1/240 line. R04 also
  requires reliable script selection. Manual findings and draft profiles are not
  fixed. Disabled/unrepresentable requirements can remain errors, visible in after.
- Handlers collect changes before editing. New models are used between rules and
  for the reopened result; no cached model is queried after mutation. Geometry is
  changed only in reliable sections/edges. Body corrections are local to runs or
  paragraph line spacing, never shared styles. R03 sets only known violating font
  slots, removes their competing theme attributes and pins supported Latin/Cyrillic
  selection to hint=default; unresolved slots remain intact. R04 writes sz/szCs,
  R05 preserves unrelated paragraph properties including before/after spacing.
- Only the main document XML ZIP entry is replaced. All other part payloads,
  including unreferenced entries, styles, themes, media, headers/footers and
  relationships are byte-for-byte preserved; entry order/metadata and archive
  comment are retained. Duplicate ZIP paths are rejected for rewriting. A runtime
  canonical-content signature ignores only allowed format properties and checks
  content/structure before and after reopening. Remaining fixable errors or failed
  checks prevent issuing a result. No-change copies retain exact original bytes.
- Added Ukrainian `oformleno fix INPUT --output NEW_FILE [--rules ...]
  [--document-type ...]`. JSON contains before, after, applied_rules without input
  or output paths. Exit code reflects after: normal EOM success still exits 3
  because manual checks remain; residual non-fixable errors exit 1; input/fix/write
  failure exits 2. README and plan document APIs, CLI, policies and limitations.
- Verification: **50 new fixer tests and 12 new CLI cases**, with **82 targeted
  API/CLI cases passed** (and 252 affected-rule/integration cases before CLI
  expansion). Combined five-rule failure: before errors=fixable=5, applied R01–R05,
  after errors=fixable=0, manual findings unchanged. Source bytes, text nodes,
  drawings and entire table XML are unchanged; non-main ZIP payloads are exact.
  All 20 T007 cases, inheritance/theme/complex-script fixes, later/landscape
  sections, unchanged manual runs, YAML autofix=false, draft/no-op copies,
  representability, package metadata, file collisions/aliases, rollback/content
  guards and no document text in logs were covered. Installed fix entry point
  works outside checkout. Existing rule tests now expect reliable errors fixable.
- Final `sh scripts/check.sh`: Ruff and formatting passed; **450 pytest tests
  passed** on Python 3.12.3. Document guard and diff whitespace checks passed.
  No YAML/source quotation, dependency or lock changes; no student documents read,
  committed DOCX, commit, push, publication or new GitHub CI run.
- LibreOffice headless opened the generated combined corrected DOCX and exported
  a valid PDF (exit 0); corrected DOCX bytes still matched the verified result.
  Startup emitted a javaldx/Java environment warning, not a document repair error.
  All generated open/export/profile files were removed. This verifies one synthetic
  result is readable in LibreOffice, not Word compatibility or T014's ten real works.
- T010 is checked. User subsequently authorized Codex for T011; see below.

## T011: structural-heading formatting R06 (2026-11-11)

- **Complete using Codex**, explicitly selected by user. Scope is R06 checks
  and reliable local fixes; no R07/page-number/caption implementation or real-work
  evaluation. Source quotes and expected YAML values were not edited.
- Added `r06_structural_headings.py` and registered its checker/fixer. Candidates
  must match names in structural_headings and have a credible heading style or
  outline level. A single final period is ignored for identity only, never removed.
  Unknown names are not required parts. Body/caption/numbered roles, fields,
  missing/conflicting styles and revisions remain manual. Explicit body_styles
  aliases from R03–R05 are respected. M01 retains mandatory-style-name review;
  R06 never assigns or renames a style.
- R06 checks alignment, caps, bold, font, size and spacing from YAML, aggregating
  known violations by paragraph and reporting uncertainty separately. Literal
  uppercase alone does not establish caps formatting. Font/size/spacing use the
  existing model, with added read-only effective_bold/caps/small_caps/alignment.
  bCs is selected for explicit complex-script runs. Full caps and small caps are
  distinct; conflicting active effects stay manual. Known small caps can be
  overridden locally when fixing full caps without rewriting Unicode text.
- Boolean resolution supports absolute direct flags, ordinary inheritance and
  single declarations per paragraph/character style level, including XOR between
  those levels. Repeated declarations with true inside a basedOn chain or true
  docDefaults combined with style declarations remain manual because of documented
  standard/Word interpretation differences. True defaults alone are known; direct
  flags can resolve independently. Sources are primary Microsoft toggle/bold/caps
  documentation and python-docx font analysis, linked in plan.md. Style revisions
  are now detected in paragraph-role metadata and character-style traversal.
- Shared `_run_formatting.py` factors existing local font/size setters from
  R03/R04 without changing their behavior. R06 plans edits before mutation and uses
  local overrides only. Known errors may be corrected while a separate unknown
  property stays manual; original run/style/field content is preserved. Page
  breaks, punctuation, numbering and unrelated properties are never fixed here.
- Fixer now supports R01–R06. Its preservation signature permits b/bCs/caps/
  smallCaps/jc changes only at XML paths of positively recognized R06 targets
  that had fixable findings before editing. Body bold/caps and heading style,
  text and page breaks remain protected; corruption-injection tests reject such
  edits. Other ZIP payloads remain byte-identical. Reopened copies are rechecked
  with fresh models. CLI help and README/plan reflect six supported rules.
- Verification: **52 new R06 tests plus two CLI cases**, **288 targeted and
  integration cases passed**. Tests cover all six properties, inherited flags,
  literal-uppercase rejection without caps, paragraph/character toggles,
  conservative ambiguous/default cases, complex-script bold, small caps,
  structural names from data, derived/alternate heading styles, optional parts,
  role conflicts/aliases, fields/revisions, partial fixes with unknown runs,
  YAML values/autofix=false, malformed properties without leaks, all package
  parts, protected text/style/page breaks/body bold and idempotence.
  All 20 T007 examples match expected R01–R06 errors/manual findings. A heading
  with all six bad properties is fixed to zero errors; its `Вступ.` text, style,
  page-break inheritance, other paragraph properties and document content survive.
- Final `sh scripts/check.sh`: Ruff and formatting passed; **504 pytest tests
  passed** on Python 3.12.3. Document guard and diff whitespace checks passed.
  No dependency/lock or YAML/source quotation changes in T011, student-document
  reads, committed DOCX, commit, push, publication or new GitHub CI run.
- LibreOffice headless opened/exported a generated R06-corrected DOCX with all
  six bad properties, including small caps and a final period. PDF header was
  verified and corrected DOCX bytes still matched the checked result. Startup
  emitted the same javaldx/Java environment warning, not a document repair error.
  All generated verification/profile files were removed. This is synthetic
  readability validation, not Word compatibility or T014's real-work accuracy.
- At T011 completion, R07–R10 remained unavailable. A valid generated lab example had 11 manual
  findings; unknown work type or qualification thesis has 12, plus runtime
  uncertainty where applicable. T011 is checked. User subsequently authorized
  Codex for T012; see below.

## T012: configured page starts and page-number headers (2026-11-11)

- **Complete using Codex**, explicitly selected by user. Scope was check-only
  R07/R10, with no caption implementation, autofix or real-work evaluation.
  Separate rule implementations/tests are registered by default. Source YAML,
  parameters, quotations, dependencies and lock file were not changed in T012.
- R07 reuses R06's heading recognition and resolves inherited pageBreakBefore,
  explicit page breaks in XML order and immediate section boundaries using the
  following section's start type. It checks authored configuration, without
  claiming actual rendered pagination. Unknown fields/content, hidden runs,
  frames, ambiguous styles and non-page section boundaries remain manual.
  A later explicit break can resolve earlier uncertainty; content after a break
  cannot prove the heading starts a page. First document content needs no break.
- R10 resolves same-type header inheritance through stored relationships without
  creating missing parts. titlePg and evenAndOddHeaders select variants; an
  explicitly declared starting number selects parity. First-header absence
  applies only to the first document page. Later first-page variants still need
  PAGE. Simple and complex fields are parsed in XML order; known instructions
  establish an ASCII number domain independently of stale cached result text.
  Unknown numbering formats/switches, nested/broken fields, tables/objects,
  revisions and continuous sections remain manual. PAGE in the footer instead
  of a missing header establishes wrong position. Potentially unused blank
  ordinary headers require manual layout review rather than a guessed error.
- DocumentModel has an explicit story_part view limited to headers/footers in
  its own package. The default main-story view still rejects header formatting.
  Read-only paragraph_property_layers includes defaults for frame/indent checks;
  effective_hidden/page_break_before support visibility and authored boundaries.
  Font slots can use the known PAGE output domain. Shared styles, defaults and
  theme inheritance remain active. Checks leave original and loaded parts exact.
- R07/R10 never advertise fixability or enter the fix registry. Existing fixes
  still support R01–R06; the after report retains page-rule errors with exit 1.
  Updated integration expectations account for these intentional residual errors.
  R08/R09 remain unavailable. Baseline laboratory examples now have 9 manual
  findings; unknown work type or qualification theses have 10, plus uncertainty.
- Verification: **72 new rule tests and three CLI cases; 363 targeted and
  integration checks passed.** Coverage includes direct/style/default cascades,
  explicit breaks and their ordering, section start types, every active header
  variant/inheritance, first document page, parity, PAGE instruction/cache
  distinction, numeric/cs fonts and size, unknown roles/fields/references,
  geometry, manual findings alongside errors, determinism and package integrity.
  All 20 T007 examples match expected R01–R07/R10 error/manual outcomes.
- Final `sh scripts/check.sh`: Ruff and formatting passed; **579 pytest tests
  passed** on Python 3.12.3, with 52 Python files formatted. Document guard and
  diff whitespace checks passed. Installed CLI outside checkout: good exited 3
  with zero errors and 9 manual findings; bad_r07, bad_r10 and bad_r10_first_page
  each exited 1 with only its intended error. All original hashes stayed intact.
  Installed fix on bad_r10 exited 1, applied no rules and issued an exact-byte
  new copy. Temporary smoke files were removed. README/plan/tasks updated.
- No student documents read, generated DOCX committed, commit, push, publication
  or new GitHub CI run. No rendered Word validation or T014 accuracy claims.
  T012 is checked. User subsequently authorized Codex for T013; see below.
  The next stage checkpoint follows T014, not T012.

## T013: figure and table captions R08/R09 (2026-11-11)

- **Complete using Codex**, explicitly chosen by user. Dependency T005 was
  complete. Scope was check-only caption rules and generated-DOCX coverage;
  T014 real-work evaluation and delegation remain unauthorized.
- Added separate `r08_figure_captions.py` and `r09_table_captions.py`, registered
  by default. Shared `_captions.py` handles semantic style/derived-style roles,
  object association, formatting and findings; `_caption_fields.py` parses fields
  and checks chapter/counter configuration. All parameters/quotes remain in the
  unchanged YAML. Read-only model additions resolve italic i/iCs and keep-next;
  bold/italic accept an explicit script selection for known numeric output domains.
- Known caption roles use YAML styles independent of typography. Conflicting
  body/heading roles, missing styles, revisions, hidden content and frames remain
  manual. Captions link to adjacent inline pictures with valid image relationships
  or nonfloating tables; preferred-side links are assigned first, reverse placement
  is an error only for an otherwise unclaimed unambiguous object. Floating/multiple
  images, images in tables, opaque blocks and missing associations remain manual.
  An unmatched object may be decorative/a layout table, so missing required captions
  are not guessed. Alternative separate table-number/title layouts stay manual.
- R08 checks alignment, font, 12 pt, italic and spacing; R09 also checks 14 pt,
  bold and inherited keep-with-next. Values come from YAML, including changed
  test profiles. Errors aggregate by paragraph; separate uncertainty can coexist
  with a known error. Reports include 1-based main-story locations/excerpts,
  source quotations and the existing parameter-source explanations from the engine.
- Simple and complex fields are parsed in XML order, including split instructions,
  quoted identifiers and supported format switches. Checks cover label/title,
  chapter.ordinal separator, numeric STYLEREF and separate SEQ names/reset levels.
  A preceding built-in heading and simple decimal numbering definition are required
  to prove chapter context. Named/derived/uncertain headings, complex numbering,
  locked/nested/broken fields, unsupported switches or explicit SEQ resets/repeats
  stay manual. Other fields that may change a counter and nested headings prevent
  local sequence certification. Current numeric results are not evaluated or
  established by stale caches. An unknown field's cache never establishes font
  slots; known literals/paragraph properties remain independently checkable.
- R08/R09 always have fixable=false and no fix methods. Existing fixes support
  R01–R06; a caption error survives the after report and CLI exit 1. A no-change
  fix issues an exact-byte new copy. All R01–R10 are now available; the valid
  synthetic lab has 7 applicable manual checks (8 without a document type),
  with additional local uncertainties where appropriate. M01–M08 remain manual;
  this is not full EOM compliance, field updating, rendered layout or T014 accuracy.
- Verification: **124 new rule tests plus two CLI cases; 401 targeted/integration
  tests passed.** Coverage includes all 20 T007 examples, known typography and
  numbering errors, independent counters across two chapters, inheritance/defaults/
  theme/character toggles, iCs/bCs, half-points, nonmultiple spacing, keep-next,
  simple/complex/split fields, stale caches and mixed result/literal runs, unknown
  roles/fields/associations, external SEQ fields and nested headings, changed YAML
  test parameters, deterministic reports, unchanged original/package parts and
  no document text in logs. Tests save/reopen generated DOCX in temporary directories.
- Final `sh scripts/check.sh`: Ruff and formatting passed for 59 Python files;
  **705 pytest tests passed** on Python 3.12.3. Document guard and whitespace
  checks passed. Installed CLI outside checkout: good exited 3 with 0 errors and
  7 manual checks; bad_r08 exited 1 with size 14 vs 12 pt at paragraph 7; bad_r09
  exited 1 with italic false vs true at paragraph 10. Both errors are nonfixable.
  manual_fields exited 3 with 0 errors and 11 manual findings. Check/fix preserved
  input hashes; caption-error fix results were byte-identical new copies. Temporary
  smoke files were removed. README, plan and task status were updated.
- No YAML, source quotation, dependency or lock changes; no student documents
  read, generated documents added to Git, commit, push, publication or new GitHub
  CI run. No Word rendering or real-work evaluation claims. T013 is checked.
  Next implementation/evaluation task is **T014**, dependent on completed
  T002/T003, but user explicitly held it during the later design-setup request.
  Its completion includes the stage-2 accuracy/compatibility checkpoint.

## Design skills and local Figma MCP setup (2026-11-11)

- **Complete, explicitly authorized by user as setup outside T014.** Updated
  constitution point 10, AGENTS.md, README, plan/tasks instructions and the
  SessionStart script: Codex is the standing choice, with no repeated tool
  questions. Checkpoints and authorized-task boundaries remain. T014 is explicitly
  on hold and T014a has not been started; no mockups or product code were created.
- Executed the requested installer as
  `npx --yes skills add Leonxlnx/taste-skill --skill design-taste-frontend --agent codex --yes`.
  Installed upstream `tasteskill 2.5.1` under
  `.agents/skills/design-taste-frontend` (40 MB, ignored). `skills-lock.json`
  records source `Leonxlnx/taste-skill`, skillPath `skills/taste-skill/SKILL.md`,
  computed hash `acda6bf83f200405aa200eb245448fdc11cfce43d97bc2d9b8bf13a27f362d95`.
  Upstream files were not edited or vendored. Reinstalling main can change them.
- Created maintained `tools/ai/skills/oformleno-figma-design/SKILL.md`, references
  for connection, tool shapes/source analysis and Taste-to-Figma/product mapping,
  `agents/openai.yaml` with implicit invocation and the TalkToFigma dependency,
  and `scripts/figma.mjs` for status, relay startup, actual catalogs/schemas and
  a read-only end-to-end probe. All project design/styling/review instructions
  now route to this skill plus Taste. Figma remains the mockup source; Taste's
  HTML/gates do not authorize a separate website, stack replacement or deployment.
  Required Ukrainian labels/report evidence and DOCX rules are preserved. The
  upstream Claude Stop hook was not registered as a Codex hook.
- Analyzed the selected checkout `/home/eugen/claude-talk-to-figma-mcp` at clean
  revision `0041874b5a2b3a46fc43c5246c834a73f7881e58`, package version 1.6.0.
  Read setup/troubleshooting/commands/architecture, actual node-tree schemas,
  font normalization, routing/queues/timeouts, plugin document info, snapshots,
  exports and comparison behavior. The skill records these source paths and
  pitfalls; the live catalog, not stale README tool counts, governs availability.
  No source/dependencies/build files in that external checkout were changed.
- Added `tools/ai/figma-mcp.toml` and activated its relative link as
  `.codex/config.toml`. `TalkToFigma` is a project-scoped stdio server using the
  selected checkout's local dist entry, absolute Node 22 path, Oformleno cwd,
  warn-level logs and a 660-second tool ceiling. User-level Codex config was
  preserved. `codex mcp list` reports it enabled; stdio Auth Unsupported is normal
  here, not an OAuth failure. No Figma personal token was required or stored.
- `tools/ai/activate_design.py` activates the config and project skill discovery
  links, preserving existing unrelated files. Temporary-tree checks verified
  relative targets, idempotence (same link inode on repeat), and no writes on a
  pre-existing config conflict. Activated
  `.agents/skills/oformleno-figma-design` → maintained skill source. The setup
  guide documents new-checkout restoration and protected-path sandbox approvals.
- Started the selected Bun relay on **127.0.0.1:3055**, owned PID 62024 at setup
  time, with local state/logs in ignored `tmp/figma-mcp/`. A repeat launch reused
  it; do not treat a recorded PID as permanent or kill a listener blindly. The
  relay is a separate process from the stdio MCP. Initially no plugin was open;
  the final probe saw one plugin and successfully read `get_document_info`,
  `get_pages` and `get_selection`, without printing live design content.
  **Zero design mutations.** Keep the plugin open for later work; routing with
  one plugin is automatic, and only multiple plugins need `join_channel`.
- Actual MCP initialize/list verified **80 tools, 5 prompts and 2 resources**.
  No optional REST tools were registered. An isolated, read-only Codex app-server
  `skills/list` with forceReload discovered `design-taste-frontend`,
  `oformleno-figma-design` and `oformleno-rule`, all repo-scoped/enabled with
  **zero discovery errors**. No agent task or delegation was started. Fresh
  sessions can discover these skills; restart if the native MCP catalog is stale.
- The project skill passed the skill-creator validator; its metadata, all local
  reference links, TOML paths/symlinks and installer provenance were checked.
  Node syntax passed. Both documented creation/update JSON examples passed the
  actual local node-spec parsers without sending a plugin command. Updated
  SessionStart output is valid JSON and names the standing Codex preference,
  current-scope requirement and design skill/MCP paths.
- The sandbox denied uv-cache writes, loopback access and some app-server startup
  operations; necessary probes/activation used approved host execution. This was
  an execution-permission issue, separate from user choosing a development tool.
  Actual Figma write/font rendering, browser gates and visual mockup review were
  not performed because this request was setup only. No real works were read;
  checker/ruleset parameters, Python dependencies and `requirements-dev.lock`
  were unchanged. Project exports and Taste runtime checks are ignored.
- Final `sh scripts/check.sh`: Ruff and formatting passed; **705 pytest tests
  passed** on Python 3.12.3. Document guard and whitespace checks passed. No
  commit, push, publication or new GitHub CI run. No extra tool-choice question
  or next-task work is needed; wait for the user's next task instruction.

## T014: first real-corpus evaluation (2026-11-11)

- **Authorized by user's "go on to work" after setup; partially complete.**
  T002/T003 dependencies were complete. Work stayed on the ten agreed private
  laboratory copies; no T014a, delegation, rule edits or parameter changes.
- Added `scripts/evaluate_corpus.py` for private collection, correction/package
  audits, LibreOffice export and reference scoring. It emits only allowlisted
  finding IDs/rules/locations/counts, never excerpts, arbitrary actual values,
  document text, private style names or raw exception/Office messages. Outputs
  are inside ignored `private/`, with 0700 run/corrected folders and 0600 files.
  The T014 parent folder was also explicitly restricted to 0700.
- Main evidence: `private/t014/run-2026-11-11-host/`, including `run.json`,
  `review.json`, `xml-audit.json`, `metrics.json`, a preserved blank review
  template and ten experimental copies in `corrected/`. All ten input hashes
  match the T002 manifest and remained unchanged. No student data entered Git.
- Baseline: **223 errors, 206 fixable, 2558 manual**, no failed/unavailable
  rules. Direct metadata review independently checked style roles/basedOn,
  paragraph alignment, field instructions, header sizes and section geometry;
  it did not use product resolvers/checkers to establish reference truth.
  This is Codex's XML review, not an independent human or rendered review.
- All 223 automatic error findings were labelled: **39 TP, 184 FP**,
  pooled finding precision **39/223 = 17.49%**. Every R04/R05 error occurred
  in the explicit program-code style inheriting the body style: 92 FP each.
  The checker mistakes inherited typography for inherited semantic role.
  Code belongs to another role/M08, not body-only R03–R05.
- Confirmed TP: R06 22 centered structural headings; R08 4 caption numbering
  violations; R09 11 caption numbering violations; R10 2 PAGE sizes 14 vs 12.
  First-report caption numbers are literal, without automatic fields. Nine
  tenth-report SEQ instructions omit the heading-level reset. No cached field
  result was used as evidence. The nearest PAGE paragraph style sets 28
  half-points with no nearer size override, including character-style chains.
- Confirmed **18 additional R06 errors hidden by manual field-marker deferral**.
  They have known structural titles/styles and inherited center alignment.
  Manual findings do not count as detections. Core recall is therefore **at
  most 22/(22+18) = 55%**, not a completed recall measurement. All 40 exact
  structural title candidates were independently inspected; all have the wrong
  alignment and configured pageBreakBefore. All sections match A4 and margins.
- Manual inventory: **70 checklist items + 2488 local automatic-rule abstentions**.
  M06 is inapplicable to all ten labs. Reviewed 36 local manual cases: the 18
  R06 violations and 18 correct configured page starts in R07. **2452 local
  abstentions remain unresolved**, along with comprehensive omission review.
  Reference coverage is marked complete only for R01/R02/R06/R07. Scoring
  keeps overall recall null, reports an upper bound, and refuses checkpoint
  readiness without reference coverage, evidence, Office checks and integrity.
- All ten copies were created/reopened. Before/after: **223 -> 17 errors**,
  **206 -> 0 fixable**, manual counts unchanged. These copies include the 184
  incorrect code-format changes and are compatibility experiments only; do not
  present them as recommended corrected work. Independent package audit retained
  entry order, all non-main-part payload bytes and main-story content/structure
  after removing property containers; Fixer's existing stricter property guard
  also passed. No original or corrected bytes changed during Office checks.
- Sandboxed LibreOffice conversions failed (exit 1, no PDF). Repeated the
  necessary collector with approved host execution: **10/10 opened/exported**,
  exit 0 and valid PDF headers. Only the javaldx environment warning appeared;
  no other detected warning/error/repair diagnostic. Temporary PDFs and profiles
  were removed. No visual LibreOffice review or Word validation is claimed.
  Document Control found **zero connected Word sessions**.
- Added 23 synthetic research-harness tests covering private output, stale or
  missing labels, evidence, duplicate/mismatched cases, manual violations as FN,
  separate caption/core metrics, partial-review bounds, thresholds, per-document
  Office/hash/preservation gates and independent detection of content loss.
- The required check script needed approved host execution because sandboxed uv
  could not lock its existing cache. Final `sh scripts/check.sh`: Ruff passed,
  formatting passed for 67 files, **728 pytest tests passed** on Python 3.12.3.
  Document guard, ignored-artifact checks and diff whitespace checks passed.
- [Evaluation report](../specs/001-mvp-checker/evaluation.md) records the method,
  per-report results, limitations and reproducible commands. **T014 stays
  unchecked and the stage-2 gate fails** (precision target 90%, recall 80%).
  At that point, remaining work included permission for the two rule regressions
  and a rerun; user subsequently approved these, and the results follow below.
  The independent omission/uncertainty review and verification in Microsoft Word
  remain incomplete. No later task, commit, push,
  publication, dependency/lock/YAML change or new GitHub CI run.

## T014: approved repairs and rerun before user signoff (2026-11-12)

- **The approved two-defect repair and rerun are complete. T014 as a whole is
  still partial.** User approved the concrete fixes with "yes you may" and
  continued after interruptions. Applied the `oformleno-rule` skill. No next-stage
  task, delegation, new rule, YAML parameter/quote, dependency or lock change.
- `_body_text.py` recognizes the explicit program-code role before inherited
  body typography. The EOM program style and its derived styles are excluded
  from R03–R05; a conflicting explicit body alias stays manual. Actual body
  failures remain detected. Fixer preserves program text, formatting and styles.
- Added `_heading_fields.py`, used by R06's shared heading recognition and R07.
  It follows complex-field boundaries through main-story paragraphs and validates
  complete spans. Literal titles before block TOC openings or after matching ends
  remain recognizable. Cached titles (even without local markers), malformed or
  unknown markers, repeated separators, inline fields, uncertain suffixes,
  revisions and cell crossings remain manual. Textbox stories are separate;
  nested result fields are supported. No field contents/instructions/caches are
  rewritten. Microsoft FieldChar primary documentation was consulted and linked
  from plan.md. Existing model/finding/fixer interfaces were retained.
- **28 new generated-DOCX regression cases** cover direct/derived program roles,
  alias conflicts, body errors alongside code, safe TOC boundaries, nested fields,
  cached cross-paragraph titles, orphan/unfinished/inline fields, revisions,
  tables, textboxes, exact program/style/package preservation and rejection of
  corrupted field instructions. Sources are saved/reopened in temporary directories.
- Two daemon interruptions left collector folders with six/eight copies but no
  final report; those partial folders are not evidence of successful evaluations.
  Added atomic per-report checkpoints and `--resume` to the research harness.
  `snapshot.json` binds checker/harness/ruleset bytes, source hashes and Office
  mode. Completed records/copies are verified and reused; unchanged orphan copies
  can be adopted; annotations and completed runs are not overwritten. Changed
  code/input/mode/copy bytes reject resumption. **Seven recovery/write tests**
  exercise actual generated files and simulated interruptions, not real works.
- Completed current evidence: **`private/t014/run-2026-11-12-final/`**. All ten
  checkpoint records and final run/review files exist. Baseline folder
  `run-2026-11-11-host/` still matches its saved whole-folder fingerprint.
- New run: **57 errors, all 57 confirmed TP, 0 FP; precision 100%** under the
  existing XML review of this same corpus. Reference labels were matched by
  report/rule/location and the exact asserted properties, with unchanged source
  hashes; they were not inferred from the new output. All 184 known code false
  positives are gone. All 18 known R06 misses are now errors, giving R06 40
  detected violations. R08/R09/R10 retain the same 4/11/2 confirmed errors.
- **Overall recall remains null**, not 100%: comprehensive omission review and
  **2452 local abstentions** remain unresolved (R03 723, R04 723, R05 623,
  R08 163, R09 219, R10 1). The new run has **2522 manual findings**, including
  70 applicable checklist items; M06 is not applicable. Coverage remains marked
  complete only for independently reviewed R01/R02/R06/R07. The 40/40 known
  R06 detections do not establish full core recall or full EOM compliance.
- New copies: **40 fixable -> 0**, total errors **57 -> 17**. Independent
  canonical-XML comparison proves the only paragraph changes are **40 local
  heading alignments**. All **94 program paragraphs**, including empty ones,
  are unchanged; every other paragraph and every non-main ZIP payload also
  matches. Input hashes and corrected-copy hashes after opening remain exact.
- **10/10 new copies opened/exported in LibreOffice headless**, exit 0 with
  valid PDF headers and zero other detected warning/error/repair lines. Only
  the known javaldx environment warning appeared. Final-run temporary PDF and
  profile directories are gone. No visual review or Microsoft Word result is
  claimed. Document Control again reported zero Word sessions on 2026-11-12;
  user was asked asynchronously to check all ten current copies in Word or
  connect Word. An intention to check is not a completed Word result.
- New `comparison.json` records the link to the original review and targeted
  preservation audit; `review.json` and `metrics.json` contain the labels/scores.
  Private one-off `compare_repaired.py` performed the assertions without exporting
  text, raw property values or personal filenames. Source docs remain outside Git.
- Final **`sh scripts/check.sh`: Ruff passed; 68 files formatted; 763 pytest tests
  passed** on Python 3.12.3. Full output is in ignored
  `private/t014/check-2026-11-12-final.log`; the earlier 756-test log predates the
  seven recovery tests. Necessary host execution used approved sandbox escalation
  for uv's cache and LibreOffice, separate from task/tool authorization.
- README, plan, task notes and the evaluation report reflect the latest run while
  retaining baseline results. **T014 stays unchecked; stage 2 is not confirmed**
  until omission/uncertainty reference review and Word validation finish. T014a
  remains unauthorized. No commit, push, publication or new GitHub CI run.

## T014: user review signoff and final metrics (2026-11-12)

- User explicitly confirmed completing both reviews after the initial approval
  was clarified. All current corrected and original SHA-256 values still match
  the reviewed run. Word success is recorded for the ten exact corrected hashes
  as **user attestation**, without a claimed assistant Word session/version.
- The user's corpus-wide body review reports no additional missed font, size or
  spacing violations. Applied this confirmation to R03–R05 coverage and their
  2069 research-review abstention labels, with the same explicit corpus-level
  provenance. It does not assert independently measured properties for each
  element and does not change the checker's 2522 manual product findings.
- Corrected an overstrict research-scoring prerequisite: spec recall is R01–R06,
  so R08–R10 abstentions do not block that metric. Full-reference completeness
  remains separate. Pending core evidence still blocks recall; any unreviewed
  automatic error, including a caption error, still blocks final precision and
  the checkpoint. Added three focused tests; 33 evaluation tests passed.
- Final **precision 57/57 = 100%; core recall 40/(40+0) = 100%** under the
  combined XML and user reference review. All 18 known misses are detected.
  Word 10/10 user-confirmed; LibreOffice 10/10 automated. The remaining 383 local
  R08–R10 uncertainties and 70 checklist items stay separately pending/manual;
  full EOM compliance and full non-core reference coverage are not claimed.
- Archived pre-signoff `review`/`metrics` snapshots. `user-review-confirmation.json`
  records the exact confirmation context, file hashes, and provenance.
  `review-assessment.json` records separate collection/scoring code fingerprints.
  Historical collection/checkpoint records and DOCX bytes were retained; only
  reference annotations and scoring changed. The original baseline is unchanged.
- Final `sh scripts/check.sh`: Ruff and 68-file formatting passed; **766 pytest
  tests passed** on Python 3.12.3. Log: ignored
  `private/t014/check-2026-11-12-review-signoff.log`. No commit, push, publication,
  dependencies/lock/YAML change or new GitHub CI run. **T014 is checked.**
  At this T014 signoff, T014a was next and no mockups existed yet. Its subsequent
  separately authorized completion is recorded below.

## T014a: Figma mockups (2026-11-12)

- **Complete under the user's separate "approve" authorization.** The user
  supplied the actual Figma link and chose “Show pricing as not yet announced”.
  File: https://www.figma.com/design/UscSNH67vwwxTFoaTj2f1h/Untitled?node-id=0-1
- Used both installed design skills and the selected local MCP. Started/reused
  the loopback relay, connected to the user's plugin, and inspected the originally
  empty file before creation. No sharing change or external connector was used.
- Created three pages: system `0:1`, checker `529:2`, landing `529:3`.
  The system root is `529:4`; desktop/mobile upload roots `529:119` / `529:768`,
  report roots `529:170` / `529:253`, corrected-copy roots `529:522` / `529:897`.
  Landing roots: 1440 `529:1028`, 1024 `529:1869`, 768 `529:2020`, 390 `529:1179`.
- There are 24 checker frames (12 states at each desktop/mobile width), four
  responsive landing frames, two button component sets with six states each,
  four reusable action components, seven local type styles and 31 variables.
  341 fill bindings succeeded. All UI is editable Ukrainian text/native layout.
- User's screenshot correction removed “КАФЕДРА ЕОМ · 2026” from all four
  landing heroes. Pricing reads “Ціни ще не оголошено”. No approved price,
  account/payment service, customer metric or testimonial was invented.
- Synthetic report: four errors, three fixes, seven manual checks; after fixing,
  R08 and the seven manual checks remain. Zero-error states retain the manual
  requirement. No real corpus/student content was accessed for these designs.
  Quotes/parameters derive from the active YAML; no ruleset was changed.
- Native snapshots reviewed desktop/mobile upload, reports/manual evidence,
  invalid input, checking/fixing, ready, zero-error and failure, system components,
  all desktop landing sections and representative tablet/mobile sections. Fixed
  horizontal auto-layout height, tablet navigation, spacing and mobile wordmark.
  Deep read of 28 frames showed no root overflow or truncated subtrees.
- Read back and verified all 100 configured prototype interaction sources.
  Supported mouse leave/up triggers need `delay: 0`. Timed triggers in the
  current MCP are incompatible with Figma's required `timeout`; checking/fixing
  therefore advance on click. Cross-page navigation uses real Figma prototype
  URLs; section navigation uses supported scroll reactions. Failed attempts were
  replaced and verified. Download is a drawn control, not an actual file action.
- `specs/001-mvp-checker/figma-design.md` records actual links, all state IDs,
  design direction, tokens, copy contract, motion intent and verification limits.
  Static Figma review is not a browser gate, functional service or keyboard test.
  Whitespace, tracked-document guard, generator syntax and task/handoff checks
  passed. Python behavior was unchanged; the previously passing 766 tests were
  not rerun for this Figma/documentation task.
  T014a is checked. T015 is next but remains unauthorized; wait for user review
  or instruction. No implementation, publication, delegation, commit, push or CI.

## T014a clarification: device presentations (2026-11-12)

- User distinguished device mockups from the previously created interface
  designs and requested iPhone, Mac and iPad presentations while leaving those
  designs intact. This extended T014a only. Used the same two design skills and
  local MCP; no delegation, website implementation, publication or original edits.
- Figma rejected a fourth page because the connected Starter file allows three.
  Created section `529:2442`, named `Мокапи · iPhone / iPad / Mac`, on page `529:2`
  at y=12000, below all original frames. No subscription or permission change.
- Five 1920 × 1200 native editable boards: overview `529:2494`, Mac report
  `529:2730`, iPad upload `529:2834`, iPhone corrected copy `529:2907`, landing
  on Mac/iPhone `529:2978`. Actual links are in `figma-design.md` and T014a.
- Built illustrative device bezels, browser/status chrome and uniformly scaled
  UI copies. No exact Apple model or physical-device testing claim. `.example`
  address is a placeholder. Existing source text/values/fonts were retained;
  long UI is intentionally clipped by the screen viewport. Device mockups are
  presentation copies, not functional uploads/downloads or a new implementation.
- iPad uses a new 768 px upload adaptation with a two-column field row and 40 px
  side padding. Hidden reference `529:2443` remains inside the new section; the
  original mobile/desktop designs were not resized. All six original source
  frame deep readbacks and original page child structures matched before/after.
- Inspected native snapshots of all five boards plus the iPad toolbar correction.
  Geometry inspection found zero visible overflow after accounting for screen
  clips. The phone download action remains visible. New board creation had no
  warnings; a preparatory tablet warning concerned ignored zero x/y in auto-layout
  and its resulting layout was visually checked. No unresolved design failures.
- Updated the handoff, task evidence and current authorization. T014a remains
  complete; T015 remains unauthorized. No commit, push or new GitHub CI run.

## T015: Ukrainian HTML report (2026-11-12)

- **Complete under the user's "continue work" instruction.** T005/T014a and the
  prior checkpoint were complete. Implemented only T015; no T016 app, deployment,
  dependency/lock/YAML/rule changes, commit, push, publication or new GitHub CI.
- `report_html.render_report_html(report)` returns a standalone document with
  embedded CSS, Ukrainian headings, grouped findings and actual/expected values.
  Locations preserve section/paragraph/page/excerpt without inventing pagination.
  Quotes and supporting quotes remain verbatim; source labels and parameter-source
  notes stay distinct. Numbers retain precision with Ukrainian decimal separators;
  known enum labels, spacing kinds and units are readable. Unknown JSON structures
  remain visible. The renderer performs no document processing, file write or log.
- Separate error/warning and manual sections, all applicable M01–M08 and local
  abstentions, counts and reasons. M06 remains excluded for labs by the engine;
  unknown type explicitly requests applicability review. Empty manual parameter
  objects do not become meaningless requirement panels. Failed/unavailable/draft
  states remain incomplete even without findings. Zero errors never claims full
  norm-control. After reports use their own remaining counts and manual items.
- Every dynamic string is escaped as text, including nested keys/values, quotes,
  excerpts, messages and source descriptions; no dynamic style/attribute/URL.
  The report makes no external requests and uses no script. Added a restrictive
  static CSP and private indexing/referrer metadata. Content is visible without JS,
  navigation uses anchors, focus rings/skip link are available, and printing is styled.
- CLI `check --format html` returns HTML on stdout; JSON remains default.
  Result exit codes and sanitized JSON errors on stderr remain unchanged.
  Installed entry point outside checkout returned valid HTML with code 1, empty
  stderr and no input path. The CLI does not write report files itself.
- Applied both design skills; read-only local TalkToFigma inspection confirmed the
  existing report/manual nodes and desktop snapshot. No Figma edits. UI follows
  the existing cards, colors and gutters with a desktop sidebar and stacked narrow
  layout. Local Funnel fonts have a system fallback; no remote font fetch or exact
  Figma typography claim. No synthetic filename or fixed sample counts in output.
- Read-only Luna exploration and Sol correctness review were scoped to this task.
  The reviewer found untranslated literal/ROMAN/ALPHABETIC caption formats. Fixed
  them and added eight saved/reopened synthetic-caption regressions; final review
  reported no remaining correctness findings. One main writer made every edit.
- **40 added cases**, including real R01–R10 output, applicable checklist quotes,
  after-fix counts, nested/hostile HTML values, grouping, incomplete metadata,
  determinism/immutability and CLI compatibility. Final `sh scripts/check.sh`:
  Ruff passed, **71 files formatted, 806 pytest tests passed** on Python 3.12.3.
  Document guard and whitespace check passed. No student files were read.
- Browser evidence: responsive desktop/tablet/mobile snapshots and full-page
  synthetic reports; 320px overflow, collisions, tap size, heading order, links,
  accessible names, focus visibility/occlusion and script-free content all PASS.
  Performance at 1440/390: 0 FAIL/0 WARN, one request, 5.6 KiB compressed, no
  remote assets, zero layout shift/long tasks. Copy lint: no failures; two warnings
  preserve source punctuation and the genuine formatting values. No real-device test.
- The generic upstream marketing gate reports **`GATE: FAIL 72 (round 1 of 3)`**;
  no waivers, changed kit or claimed pass. Its hero/CTA/picture/moment, section-height,
  card-inset/alignment and source-label contrast assumptions conflict with the
  existing report interface and project adaptation. All 72 targets are retained
  in `specs/001-mvp-checker/html-report-verification.md`. An earlier full consistency
  run was interrupted and is not counted as completed. Required uv-cache and local
  browser access used approved host execution after sandbox restrictions.
- Synthetic previews are ignored: `tmp/t015/report.html`, `after.html`, `zero.html`;
  final responsive captures/tiles and perf evidence are also under `tmp/t015/`.
  They contain generated text only. README/plan/task evidence are updated.
  **T015 is checked; T016 remains unauthorized.**

## T016: local Streamlit checker (2026-11-12)

- **Complete under the user's "continue" after T015.** T010/T014a/T015 dependencies
  were complete. Applied the two design skills and Sites' local-only workflow;
  no site registration, publishing or hosting change. T017 is still unauthorized.
- Added `app/streamlit_app.py`, `oformleno.web`, packaged HTML/CSS/JS assets and
  `.streamlit/config.toml`. Streamlit 1.67.0 added with its hash-pinned dependencies;
  uv compile/sync and editable reinstall succeeded using approved host access
  after the sandbox denied its existing cache. Wheel audit confirms all UI assets
  and no student DOC/DOCX files. No rule, YAML or quote changes.
- The small v2 component provides actual Ukrainian browser controls; the native
  file uploader lacks a full locale API. FileReader sends a one-shot upload trigger
  only after Check, clears the file input/filename and retains no persistent source
  widget value. The server validates payload/base64/decoded limit and DOCX, consumes
  and clears the event on success/failure, and uses existing checking/fixing code
  in memory. No uploaded file, temporary DOCX or shared document cache is created.
- One processing request prepares before/after reports and a corrected copy, so
  source bytes do not wait for the later action. The UI explicitly says the copy
  is prepared during processing, then offers review and download. No-fix inputs
  retain no unchanged source download. Only reports and a changed copy remain in
  `WebState`; reset clears them. Copies download through Blob URLs with generic
  Ukrainian filenames; URLs are revoked during cleanup. Stale outputs are removed
  on new failures; failed copy preparation leaves only the initial report/error.
- Existing HTML report evidence/escaping is reused; file names/statuses are real
  text nodes. Manual checks and residual errors remain after correction, with no
  full norm-control claim. The source profile is EOM/laboratory only, as in Figma.
  Uploaded input cannot change trusted component code. No raw exceptions are logged.
- Source/control contracts were explored by read-only Luna. Read-only Sol reviewed
  correctness/coverage and the later scrolling, localization and harness deltas;
  no remaining findings. Main agent made all edits. Read-only local Figma inspection
  covered document/pages/selection, upload nodes and the desktop snapshot. No Figma edits.
- **32 new pytest cases** exercise generated DOCX for R01–R06, check-only/manual
  inputs, input hashes, inclusive decoded 20 MiB limit, malformed events, private
  errors, copy failure, reset/stale states and session isolation. Four run the real
  app through Streamlit's component trigger protocol. Both public state and all
  serialized internal widget states contain no source bytes/filename after processing.
  Targeted web/app/CLI tests: 75 passed. Final **`sh scripts/check.sh`: Ruff passed,
  77 files formatted, 838 pytest tests passed** on Python 3.12.3. Later UI-only edits
  passed Node syntax and browser verification; no unchanged Python suite rerun.
- `scripts/verify_web_frontend.py` generates an isolated browser harness with only
  synthetic data and actual `web.py` results. Real component code passes actual
  File/DataTransfer/FileReader validation, byte identity, name HTML escaping,
  input clearing, reveal/reset, residual R08/manual evidence, exact corrected Blob
  SHA-256 and URL revocation. Its adapter supplies precomputed actual reports; this
  is not claimed as a live-browser-to-server upload/download. AppTest covers the
  actual backend separately. Desktop/mobile captures show `FRONTEND: PASS`.
- Responsive captures inspected at 1440/1024/820/768/390. Long pages use window
  scrolling. The primary download is immediately after counts. Native Streamlit's
  skip link was translated as actual accessible text; duplicate links removed.
  Gate browser basics pass 320px overflow, collisions, tap size, headings, visible
  unoccluded focus and accessible names. No narrow findings or probe errors.
- Upstream **`GATE: FAIL 17 (round 2 of 3)`** remains: marketing hero/picture/moment,
  wrapper/grid assumptions and three static framework focus-rule warnings. Actual
  interactive focus passes. No waivers or changed kit. Standalone layout check
  errored `Cannot read properties of undefined (reading 'map')` after its first
  capture; no full layout-script pass is claimed. Separate screenshots cover all sizes.
- Live interface perf: **4 FAIL/4 WARN** across 1440/390 due to Streamlit's 2231.8 KiB
  parsed JS and 532.7 KiB fonts; about 2.8 MiB transfer, 70–71 requests. Local FCP/LCP
  medians 808/780 ms, blocking time 93/77 ms, layout shift .080/.000, no broken requests.
  This is not T020's 30-page DOCX timing or a hosted guarantee. Fonts fall back to
  system faces when Funnel is unavailable. No physical-device testing is claimed.
- Complete evidence and every open gate target: `specs/001-mvp-checker/web-demo-verification.md`.
  Ignored `tmp/t016/` holds generated browser data/captures/perf results. Verification
  server bound only 127.0.0.1 and is stopped at teardown; README gives the launch
  command. Document guard, whitespace and local documentation links passed.
  No real student work accessed, commit, push, publication or new GitHub CI.
  **T016 is checked; T017 is the first unfinished task, still unauthorized.**

## Verified AI setup and local checks

- `core.hooksPath` is `.githooks`; the pre-commit hook is executable.
- `.agents/skills/oformleno-rule` links to the maintained source in `tools/ai/`
  and the skill appears in Codex's live catalog.
- `.codex/hooks.json` matches its maintained source. SessionStart is enabled
  and trusted, with zero discovery errors (verified 2026-11-10).
- This Git repository needs its own trusted entry in the user Codex config.
  In Codex 0.167.0, parent-folder trust alone yielded zero discovered hooks;
  explicit trust for `/home/eugen/oformleno` yielded one. A separate project
  `config.toml` was not required.
- The skill passed validation; the context hook returns valid English JSON.
- T001 environment verification passed installation, Ruff, formatting, and its
  original 6 tests. Later task verification totals are recorded above.
- `requirements-dev.lock` pins versions and hashes for Python 3.12/Linux x86_64.
  Use the setup and lock regeneration commands in `README.md`.
