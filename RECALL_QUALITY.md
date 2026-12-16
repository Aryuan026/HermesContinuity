# Recall-quality candidate — 2026-10-23

Scope: improve question-driven recall locally before resuming Hermes upgrades.
Primary repository: HermesContinuity. Mother AsherieSystem is read-only. No
merge, deployment, production configuration, live corpus, provider/QQ traffic
or GitHub Actions is part of this change.

**2026-11-15 authority update:** the owner subsequently authorized absorption,
merge of the original PR #10, Continuity-only Tencent deployment and Assembly
synchronization. Earlier candidate-only restrictions below describe their
dated stages. Hermes stays on the accepted 0.21.5 host; no Actions, model,
budget, SOUL, canonical-history or other-plugin change is authorized here.

## 2026-12-16 optional helper failure parity (source only)

Against `ecf88b59`, the new comparisons exposed lost verified excerpts on
planning/selection failures. Missing transport, timeout, bad Unicode, malformed
protocol, incomplete finish, inadmissible selection input or a fabricated ID
can now produce **lexical, unconfirmed** quotes. Valid empty results stay empty.
Cancellation and owner read/proof failures do not start another search.
The helper calls share a deadline with up to one second (at most 25%) reserved
for local work. This is not a hard wall-clock bound on synchronous SQLite.

Planning failure uses the ordinary lexical query and eligible prior subject.
After planning, one pool shares the existing three query slots between literal
question, eligible subject and planned keywords. On selector failure only
the original lexical terms rank that pool, not generated synonyms. A verified
plan's single time range intersects the explicit conversation window and the
as-of cutoff. Calendar pages bypass the helper. There is no second hydration,
per-topic Home scan or guarantee of identical candidate coverage under saturation.

Both lexical modes can put a later named user-role correction before an older
titled quote. A detected dependency that does not fit also excludes the old
quote. This is a narrow ordering hint, not recognition of arbitrary aliases,
implicit reversals, mixed independent time ranges or authorization. The
successful helper still returns a summary linked to group IDs, not Home's
passage addresses. Neither IDs nor delivery certify a summary's factuality.

Local Python 3.11 and 3.12 on the same 29-artifact host (`06501c3`):

- 112/113 each across lexical, timeline, recall, runtime, plugin registration,
  H13 v3 and real-host recall. All seven new methods passed. Both versions
  retained the raw runtime carrier-replacement fixture failure. The separate
  raw paired entrypoint also lacked the Global Hot marker. Both reproduced
  on the unmodified baseline. Relay scope cleanup warnings were observed in
  the combined runs; attribution remains open.
- Disposable .21.5 fixture adaptations: runtime + paired entrypoint 44/44 and
  paired replay 6/6 each. The obsolete diagnostic-only hunk for
  `test_real_host_recall.py` did not apply and was excluded, leaving that file
  unmodified by the fixture. Product origin and unprojection behavior unchanged.
- Real discovery and Agent, substitute helper and final SDK, temporary SQLite:
  rejected invented ID → actual original in final body → body-free receipt;
  manager reload → normal semantic selection → second receipt. No checkpoint.
  This does not measure live provider relevance, QQ or availability.

## 2026-12-01 selected-original and follow-up maintenance

Owner authorized absorption, local comparison, then merge/deployment on positive
results. Baseline is public/installed `e307e395` (tree `68b696ba`); donor is
read-only release `32db3acc`. This is Continuity-only maintenance on the same
accepted `.21.5@06501c3` host, not host-version migration.

The four new comparison methods reproduce the old implementation's gaps
(six failed assertions, no harness errors):

| Neutral case | Old source | New behavior |
| --- | --- | --- |
| 311-character parcel original, condition at end | condition clipped despite spare room | complete original, one copy; other three groups retained |
| `那台届时几点、去哪儿取？` | preceding subject not searched | bounded visible subject retained; named new-object negatives unchanged |
| explicit switch from order AA-123 to a named umbrella | old order borrowed as context | new subject used; quoted/hypothetical/detail-only negatives keep original topic |
| Rivo ferry + incidental `大家都觉得他们太草率` | top four all incidental topics | ferry record reaches top four; direct and feeling-question positives retained |

Exact short-group text is whitespace-normalized and role-labelled, at most
480 characters. All eligible 220-character previews are reserved first; only
remaining output room can replace one with its full original. Tighter budgets
keep the same selected groups and revert to original excerpts, not duplicated
text. The same H13 group proof is revalidated; bodies are never persisted in
receipts or checkpoints by this recall path. Native query/admission/workset,
four-group and shared output limits are unchanged. Record timestamps are
explicitly utterance time, not appointment or handover time.

The new real-host case runs four questions through actual discovery,
`AIAgent.run_conversation`, native search, captured final SDK bodies and real
post-settlement/SQLite readback, with manager reload between turns. It checks
four body-free delivery receipts and rejects any auxiliary recall call. Provider
responses are substitutes, not evidence of natural model answer quality.

Intermediate results remain part of the record: the longer date explanation
initially made the existing 800-character calendar-page test fail on both
interpreters. Redundant header wording was shortened, not the test weakened or
budget increased. A first paired materialization missed its already accepted
test-only fixture patches; those two failures were corrected in the disposable
fixture, not in product classification. A new multi-question attempt using the
16-MiB image fixture hit `native_search_sqlite_toobig` on the short-Chinese
follow-up. It was safely refused. This maintenance does not fix or qualify that
combination. The quality case uses ordinary 64-KiB images; the original separate
16-MiB image / live-hole / reload / calendar / provider-error regression remains.

Final focused selection: **63/63, zero skips** on Python 3.11.15 (114.921 s)
and Python 3.12.13 (119.174 s). Paired native entrypoints: **6/6** on each
(9.177 / 12.805 s), using the unchanged accepted .21.5 test-only fixtures in
disposable copies. Ruff and diff checks pass. No Actions, forced live
compression, provider/QQ canary or corpus changes form part of this maintenance.
Exact installed source and health belong in the dated private Assembly receipt.

Broad replay on 3.11: **357 tests / 352 passed / 4 failed / 1 conditional skip**,
162.958 s. The same four native `plugin_id` trace-fixture mismatches listed in
the November record remain red. No trace field or assertion was weakened.
An earlier broad process was terminated after a SQLite mutex wait; a diagnostic
repeat completed with the counts above. The untouched predecessor's isolated
continuous-append case also passes (3.449 s). The first stall's cause remains
unattributed; it is not counted as a successful run or called a repaired bug.

## 2026-11-15 maintenance and deployment qualification

Donor release `5a5f77f1ef26c75fa85184ead5d7951c2e344b05` adds original-query
protection during contextual recall and object/time/completion/speaker-aware
historical-reference guidance. The implementation keeps separate native search
slots, original-first group admission and rank interleaving, with original
question excerpt anchors. Quoted names and existing identifier/calendar rules
remain. No extra auxiliary calls, Warm hints, JSONL cache or Dreaming code.

Broader qualification identified two integration defects in the earlier
candidate, rather than dismissing every old test failure as a fixture issue:

- A combined rolling bridge and live recall unioned their source IDs, but the
  unchanged checkpoint store correctly requires exactly the bridge IDs.
  Preserve checkpoint receipt IDs; recall retains its own validated proof/hash
  and body-free group count. Combined markers also retain checkpoint revision.
  No store validation, CAS, checkpoint format or source proof is loosened.
- Recall/timeline opened fresh validation readers while retaining the hydration
  snapshot. A pending rollback-journal writer can then block both readers.
  Close the hydrated snapshot before fresh validation, still validating before
  return and again at execution/settlement. A deterministic real SQLite writer
  reproduces `database is locked` before the correction and passes afterward.
  No retry, WAL-mode change, larger timeout or source-budget increase is added.

Initial runs are retained: 56/56 on 3.11; 3.12 first missed the warranty
reference, then passed 56/56; after the checkpoint correction another 3.12
failure captured `OperationalError: database is locked`. Intermediate broad
runs were 350 tests / 7 failures / 1 skip and 351 / 5 / 1, not Green.
The old paired harness had five failing nodes on both candidate and untouched
`7945e296`; that did not prove production `75aecd6` failed. After repairing the
actual receipt-ID defect, all six paired tests passed on both interpreters,
including worker-only preparation, pending-publication recovery, reload,
fallback and source rewrite/rewind rejection. They use the already accepted
test-only .21.5 origin/shared-writer fixtures in disposable copies, not weakened
product proofs.

Final focused selection: **58/58, zero skips** on Python 3.11.15 (103.463 s)
and Python 3.12.13 (106.389 s). It retains native search, four new question/
reference checks, the receipt-ID positive for both new/reused checkpoints,
the SQLite-lock regression, real Agent delivery/reload/calendar/error paths,
opt-in auxiliary tests and H13 preservation. The real current-question probe
competes with 40 context-only groups and reaches the final provider body with
the warranty answer, unchanged current question and no recall model calls.
Earlier failed runs are not counted as passes.

Final .21.5 paired replay: **6/6** on 3.11 (5.133 s) and 3.12 (11.091 s).
Final broad replay: **352 tests, 347 passed / 4 failed / 1 conditional skip**
(168.259 s). The four remaining nodes are the middleware fixture's exact trace
comparison: native .21.5 adds `plugin_id` to the expected source/reason entry.
All four reproduce on untouched `7945e296` in 0.007 s with the same fixture
patch; they are not hidden or counted Green:

- `test_moa_prepared_request_is_unsettled_and_never_publishes`
- `test_no_post_never_publishes`
- `test_real_registry_delivers_once_and_only_post_publishes`
- `test_stored_projection_detects_drift_and_post_cannot_publish`

All are in `test_hermes_middleware_integration.HermesMiddlewareIntegrationTests`.
No product trace field was removed to satisfy them. The independent paired
replay above reaches actual post-settlement, reload, fallback and rejection
assertions. Ruff and `git diff --check` pass; no Actions were run.

Merge/deployment recovery axes: source **yes**, artifact **yes**, dependencies
**no**, managed paths **no**, unit definitions **no**, secrets **no**, capability
**yes**, rollback locator **yes**. Deploy only through the existing custody Git
mirror and official exact-ref installer, preserving configuration/data/other
plugins; retain `75aecd6` as source rollback without restoring old databases
over new messages. Target identity and health belong in the dated private
Assembly receipt, not an inference from this local synthetic-provider run.

## Exact comparison points

- Plugin baseline: accepted H13-v3
  `75aecd6d6544f3dcb313c42bf917c4a015a31cea`, not the older public `main` tree.
  A PR against public main consequently also carries that previously accepted
  prerequisite; the new recall delta is the diff after `75aecd6`.
- Mother remote release branch readback:
  `9e4ca4bd82c9cd1f5293193f5d14bb8d22a59b3e`. Remote default `main` still points
  to older `a80850bd`; it is not the current recall implementation.
  The owner-approved follow-up additionally inspects merged PR #388 at
  `26681d182337b24a645cc8ce3353e56a54acb45d` on the same release branch.
- Test host: exact accepted 29-artifact 0.21.5 source
  `06501c37567a50f8c3ee65bc359a1caae921d74f`. No host source was changed.
- The old graph guide is sealed at `0adda1b4` and is navigation ancestry only;
  the portable graph index is absent in this local brain checkout. Current
  donor Git objects, source and neutral tests supply this comparison.

## Retain / adapt / do not port

| Mother behavior | Hermes correspondence |
| --- | --- |
| Optional auxiliary recall, working lexical OFF path | `recall_auxiliary_enabled=false` by default; explicit true retains the accepted two-call path. Rolling summaries remain enabled. |
| Source-text Chinese/ASCII terms and recent-topic continuation | Adapt term extraction and pronoun hints from the original visible user carrier, bounded to 600 characters. No tool, notice or native summary becomes the hint. |
| Preserve relevance across query routes | Native queries share the existing bounded group pool, then bounded BM25-style relevance chooses output. Equal scores preserve existing owner order. No newest-weak-hit promotion. |
| Original role-aware passages instead of leading truncation | Allocate 220 characters per group before locating matching sentences, preserve short answers/negations and mark omitted text. At most four quoted groups. |
| Exact source readback | Existing canonical proof checks at plan, execution and post-settlement stay authoritative. Recall never retires or CASes a checkpoint. |
| Warm coverage reuse, memory hint aliases, Home UI and other organs | Not ported: Hermes has no equivalent owner-bound Warm coverage carrier here. No shadow store, second memory/search service or fabricated aliases. |
| PR #388 subjectless follow-ups and event dates | Adapt full-match follow-up grammar and preserve literal event-date terms. Do not port the temporal engine or Warm gate. `reference_at` remains the as-of upper bound; OFF mode does not claim chat-date filtering, date-format equivalence or semantic interpretation. |

The predecessor's source/output/shared workset limits remain: 24 complete
candidate groups, 2,048 rows / 4 MiB, 24k estimated source tokens, shared 2,048
output tokens, three native queries of at most 80 characters / 64 hits / 50-ms
SQL progress deadline each. These limits are not exhaustive recall or a hard
wall-clock/tokenizer guarantee.

## Integration defects found while testing

1. Native CJK/trigram search owns quoting. Pre-quoting every token changes that
   grammar. Word terms use source letters/digits/CJK; literal event-date keys
   retain their source punctuation and use the same native sanitizer/router.
2. Without an available CJK index, two-character fragments can take a LIKE
   path. A 16-MiB historical image correctly trips SQLite's value guard. Only
   explicit resource-limit outcomes (`SQLITE_TOOBIG`/`SQLITE_INTERRUPT`) may
   coexist with separately successful verified queries in lexical mode. The
   projected body says coverage is incomplete. All failed/no-result queries
   stay unavailable; changed sources/corruption are never skipped. No larger
   SQL value budget or new retry/store is introduced. Legacy auxiliary mode
   remains atomic.
3. The existing group owner already withholds the unfinished current user row.
   A focused regression verifies completed history still wins and its proof
   survives answer storage. No new tail field or identity protocol is added.
   The real Agent fixture now also reuses the already accepted .21.5 registry
   writer pattern (M5 `continuity-shared-writer.patch`), with the released
   .20.5 direct-writer fixture retained where that registry does not exist.
   This is test ownership alignment, not a runtime algorithm repair or a manual
   preparation join. Earlier intermittent source-change receipts remain failed
   evidence; they are not counted as successful delivery.

## Local verification

Commands use the existing Python 3.11.15 interpreter/test dependencies and
Python 3.12.13 with those already installed Python dependencies on `PYTHONPATH`.
`HERMES_DISABLE_LAZY_INSTALLS=1` prevents unrelated provider SDK downloads.
Test databases and provider responses are disposable/synthetic. No real chat
was read or used as a fixture.

| Final focused selection | Python 3.11.15 | Python 3.12.13 |
| --- | --- | --- |
| Original candidate at `4bd7a4d`: lexical, opt-in, registration, H13-v3, real Agent recall | 39/39, 63.529 s | 39/39, 65.368 s |
| Follow-up: same selection plus four subjectless/date checks | 43/43, 75.756 s | 43/43, 76.688 s |
| 2026-10-26 successor: identifiers + calendar pages + retained selection | 52/52, 93.706 s | 52/52, 96.173 s |
| Conditional skips in this final selection | 0 | 0 |

The original ten lexical checks cover short Chinese objects, English terms,
pronouns versus newly named topics, original negations/conditions, sentence and
length boundaries, unrelated/empty queries, oversized groups, native search,
partial query failure, source rewrite, pending user rows and answer readback.
The real entrypoint includes a 16-MiB historical image, an old live hole, actual
discovery and `AIAgent.run_conversation`, final provider-body capture, two
body-free delivery receipts across manager reload, and a synthetic provider
error that adds no delivery. Recall auxiliary call count is zero; no pending
tail field, weakened assertion or manual post-settlement call is used. The
retained opt-in mode still passes its eight original recall regressions.

Four successor checks add full-match subjectless follow-ups (cost, final date,
location), absent-context/new-topic negatives, and Chinese/full-year/slash/hyphen
event-date keys. The native tests reach real bounded search, final-body proof
and body-free post-settlement without an auxiliary call. They retrieve an event
in December from a conversation stored in August, reject later-than-as-of
records and an unmatched date, and preserve the original current question.
The two unit checks first reproduced the unmodified predecessor's seven missed
subcases. No temporal engine or relative conversation-date filter is added;
date-format equivalence is not promised, and the retained opt-in planner is
unchanged. The follow-up changes only `recall.py`, its existing test module,
this report and the provenance record; the earlier broader-suite failures
below were not rerun or relabelled by this focused verification.

Reproduce against the exact host with the existing test dependencies available:

```sh
HERMES_DISABLE_LAZY_INSTALLS=1 \
HERMES_SOURCE_ROOT=/absolute/exact-06501c3 \
PYTHONPATH=/absolute/exact-06501c3:/absolute/existing-test-dependencies:tests \
python -B -m unittest test_lexical_recall test_recall test_plugin_registration \
  test_h13_v3_adapter test_real_host_recall test_timeline_recall -v
```

Two initial offline test starts attempted the host's optional Bedrock package
installer before the existing isolation flag was restored. The identified test
and installer processes were terminated; final runs use the flag and do not
install provider dependencies. An upstream CJK extension was also compiled and
load-probed only as a temporary local diagnostic, not installed or required by
the final selection. Successful partial-query delivery is tested with the
original resource guards, without an enlarged value limit.

The broader non-entrypoint run initially executed 326 tests, with 1 failure,
3 errors and 22 conditional skips. Each of those same four outcomes was then
reproduced on the untouched `75aecd6` control with the same host:

- `test_history_portability.HistoryPortabilityTests.test_a2a_direct_title_writer_preserves_proof_including_noop`
- `test_history_portability.HistoryPortabilityTests.test_api_session_handlers_capture_direct_insert_delete_and_ignore_title`
- `test_history_portability.HistoryPortabilityTests.test_tui_branch_writes_real_child_but_cannot_borrow_parent_proof`
- `test_runtime.ContinuityRuntimeTests.test_replaced_original_carrier_fails_open_current_without_settlement`

The first three are old fixture/API differences; the fourth is an existing
overlay expectation. They remain red, not a newly created Green allowlist.
No claim of an all-Green host/plugin suite follows from focused recall checks.

## Assembly impact and stopping point

### 2026-10-26 successor: identifiers and calendar pages

Owner-approved delta after `c42ab440b2c433ed7251e870975f0af39a90603d`:
mother release `68593c64dbf94c3db64b1a73de13927431601921`, PRs #392 / #425.
The existing subjectless/event-date behavior and optional auxiliary switch stay;
the previous no-calendar-engine statement describes the earlier increment.

- Complete Latin identifiers share one boundary rule in terms, ranking and
  passage anchoring. Native search still owns punctuation/quoting. Positive
  `.`, `_`, `-` names reach native search and physical settlement, while
  different prefixes, suffixes and compound names earn no literal credit.
- Topic-free calendar recaps use the donor's pure grammar, then the existing
  group index, not lexical top-K. One additional SQL index supports bounded
  `(event_at, ordinal)` seek pages of up to four complete groups. Existing
  2,048-row / 4-MiB hydration, source/output/shared budgets and H13 rules stay.
  Timestamp bounds are UTC-normalized, inclusive to SQLite microseconds and
  capped at the request's as-of time. Calendar interpretation retains the
  supplied reference offset; the default runtime clock supplies UTC.
- A frozen compact prefix plus time bounds prevents new appends changing an
  ongoing recap, without rejecting ordinary appends. Source rewrites, domain
  changes and group-rule disagreement are rejected. No history bodies enter
  the index or cursor. Existing origin-bearing group projection is reused.
- Output says that it contains excerpts and whether complete-group coverage
  of the frozen range is finished. A budget omission stops the page before
  that group; continuation starts there, not after it. Oversized first groups
  fail visibly; no larger budget, skipping, or whole-history model pass.
- `llm_request` consumes first pages and explicit `继续回顾` / `下一页` follow-ups.
  The existing receipt stores only hashes and integer counts; preparation,
  projection and unverified requests never advance it. Same-turn retries reuse
  the frozen plan. Visible original-user sequence fingerprints bind a receipt
  to that dialogue, allowing failed-continuation retries but not borrowing from
  an intervening topic. Manager reload reuses the receipt. Native compaction or
  loss of the original visible sequence may require a new explicit range;
  there is no heuristic cursor recovery. Neither mode adds recall model calls
  for these calendar pages. Rolling summaries/checkpoint publication are unchanged.

The final selection adds identifier, calendar, budget/retry, empty-snapshot,
source-conflict and native settlement checks. Real discovery plus
`AIAgent.run_conversation` additionally delivers a four-group page, reloads the
plugin manager, then delivers the remaining three, checks body-free receipts,
and retains its synthetic provider-error negative. Disposable SQLite/provider
fixtures are not a natural model-quality or live QQ acceptance claim.
Old checkpoint/receipt preservation remains covered by the retained H13 tests.
The four earlier broader-suite red outcomes above are not reclassified.

Assembly eight-axis successor check: source **yes** (review candidate);
artifact **yes** (branch publication); dependencies **no**; managed paths **no**;
units **no**; secrets **no**; capability **yes** (identifier/calendar behavior);
rollback **no** (additive SQL index and receipt keys, no checkpoint/table-format or
canonical-data migration; old readers ignore these additions). This records
candidate impact only, not a selected pin, installation or deployment. No
HermesPrivateAssembly write is in this authorization. Independent read-only
intent audit: PASS. Local tests, PR publication, external review and natural
acceptance remain distinct.

The final successor selection is **52/52 with zero skips** on each interpreter
(3.11.15 / 3.12.13); Ruff checks and `git diff --check` also pass. The retained
synthetic duplicate-service and provider-error logs are expected negative cases,
not hidden test failures. First budget-test calibration selected too little
space even for the page header; its explicit character estimator now gives a
deterministic partially filled page and verifies that the next group is not lost.

### Earlier 2026-10-23 candidate impact

Eight-axis check: source identity **yes** (candidate only); artifact publication
**yes** when this review branch is pushed; runtime dependencies **no**; managed
production paths **no**; units **no**; secrets **no**; capability contract **yes**
(explicit lexical/auxiliary modes); rollback **no** (no schema/store mutation).
This impact is recorded here only. HermesPrivateAssembly is not written and no
selected production pin is advanced. Installation/deployment later needs its
own source/config receipt and assembly synchronization.

Stop after local verification and review publication. Local quote delivery and
real `AIAgent` code with a synthetic provider are not natural recall quality,
live latency, model output quality or owner acceptance. Hermes version tracking
does not resume automatically.

Independent intent audit: PASS after confirming there are no cross-repository
writes. All source-delivery commits use `[skip ci]`; no Actions run, merge or
deployment is requested. External review and natural-quality acceptance remain
separate from this local candidate.
