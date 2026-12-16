# Hermes Continuity

Verified maintenance lane: **Hermes 0.21.5 + the accepted 29-artifact host**
(`06501c37567a50f8c3ee65bc359a1caae921d74f`). Plugin manifest: 0.4.2;
installation identity is the full Git commit, not that version label alone.
Hermes 0.22 / 0.23 are not qualified by this recall maintenance.

Hermes Continuity gives a Hermes conversation a bounded rolling bridge across
context compression. It reads Hermes's canonical session history, builds an
exact-source checkpoint, and inserts only the recent bridge into the current
provider request. It also exposes a profile-local, read-only canonical-window
service so a separate Global Hot plugin can assemble recent complete visible
interaction groups from other Hermes mouths without reading `state.db` or this
plugin's metadata schema directly.

The first policy is intentionally conservative:

- recent bridge horizon: 72 hours;
- exact source budget: 24,000 tokens;
- accepted bridge output budget: 2,048 tokens.

The plugin is request-only. It is not a Hermes memory provider and does not
replace or control Hermes's native compressor. It does not copy the transcript,
create FTS tables, or register a search tool. Original sentences remain owned
and retrievable through Hermes `state.db` and native `session_search`.

## Delivery contract

For each supported request, the plugin:

1. on the optional Block 3 host, reads a bounded complete-group window over a
   validated incremental prefix; on the twelve-patch host, retains the Block 1
   row/byte-gated full-prefix reader;
2. compiles a bounded checkpoint and recent bridge;
3. projects that bridge into the current real user carrier;
4. accepts only a host-resolved context window with explicit provenance,
   applies a conservative margin to catalog/cached values, and leaves
   fallback/unknown windows native;
5. asks Hermes to estimate and, when necessary, remove only its own bridge
   from the final SDK provider body after provider preflight and Relay
   rewriting; and
6. performs checkpoint CAS only from `post_api_request`, after the projected
   body has physically reached the provider path.

Checkpoints and receipts live in a separate plugin-data SQLite database.
Both database paths are fixed by the active Hermes profile: canonical reads
use that profile's `state.db`, while Continuity metadata uses
`plugin-data/<host-owned-plugin-namespace>/continuity.sqlite3`. Neither path is
a plugin setting, so one profile cannot be configured to borrow another
profile's transcript or checkpoint realm.
Checkpoint v2 stores the generated rolling-bridge body together with source
IDs, fingerprints, hashes, and revision state. It does not copy canonical
transcript sentences. Delivery receipts and public traces contain only IDs,
hashes, counts, status, and timestamps. Ambiguous clone history, source
rewrites, unsupported carriers, and incomplete scans fail closed to the
unchanged Hermes request.

`max_full_prefix_physical_rows` defaults to 2,048. A session with more
physical rows is left on Hermes's native request path before Continuity asks
`SessionDB` to decode the complete compacted history. This is a latency and
memory guard, not a replacement for the compact prefix-proof design required
to provide Continuity bridges for arbitrarily long sessions.

### Block 3 long-history implementation candidate

The additive `hermes-0.20.5-incremental-history.patch` enables body-free host
change capture/canonical indexing and compact checkpoint v3. It applies after
the original twelve patches, followed by `hermes-0.20.5-history-value-guard.patch`
to bound SQLite value materialization during probes and reads. The original
fourteen artifacts are unchanged by the additional Block 4
`hermes-0.20.5-history-quantum-progress.patch`: it closes preparation pages
between complete rows with time reserved for cursor publication, retaining
the original SQL deadline, row/byte ceilings and proof rules. Without the indexed host seam the
accepted Block 1/v2 protection remains active.

`hermes-0.20.5-history-origin-recovery.patch` additionally preserves producer
tags in Gateway replay and recovers a proven lost notification tag in indexed
clone views. It does not discard dialogue groups, rewrite canonical rows or
infer human origin from text. All other signature conflicts remain errors;
old index proofs are revalidated under canonical rule v2. This indexed repair
does not relax the separate legacy/recent-window reader used by Global Hot.

The additional `hermes-0.20.5-history-streamed-values.patch` permits giant
stored values to be verified in 64-KiB chunks without loading their full
body. Complete identity hashes and checksummed range descriptors stay private;
foreground fragments revalidate their source before reading. The 4-MiB page
and complete-group limits remain. Recorded image meanings enter the bridge,
not historical pixels. Giant text still requires bounded fragments and may
explicitly exceed the current summary workset; this is not unlimited decoding.
Canonical rule v3 rebuilds derived proofs, not canonical messages. This source
candidate still requires target qualification and review before deployment.

One background worker validates history in finite pages without calling a
model. The foreground reads only a bounded recent complete-group window;
index completion does not summarize all history or grant retirement authority.
V3 uses a separate table in the same plugin database, preserving v2 rows and
receipts. Successful post-delivery CAS means `stored_unvalidated`, not reusable:
each subsequent use verifies its compact proof against the canonical source.

### Question-selected recall (additive host patch 18)

The nineteen-patch candidate also delivers an ephemeral historical reference
selected for the current question. It can cross an old live hole without
retiring it. The recall-quality candidate defaults `recall_auxiliary_enabled`
to `false`: source-text keywords and the preceding visible user carrier supply
bounded lexical queries, and Hermes native FTS/LIKE returns body-free positions.
For a follow-up that borrows the preceding topic, the current question keeps
its own search and ranking route; contextual hints cannot replace its terms or
consume all candidate positions. Quoted references keep object, time,
completion and speaker relationships distinct: an old assistant inference is
not human confirmation.
Full-match time/place follow-ups can borrow the preceding visible subject;
an explicit human topic handoff uses the newly named subject instead. Compound
questions reduce overlapping fragment votes without inventing aliases.
Up to 24 complete verified groups are hydrated within 2,048 rows / 4 MiB.
Bounded relevance ranking then delivers at most four role-labelled original-text
passages, with visible ellipses, rather than a generated recall summary. The
already selected short originals (at most 480 role-labelled characters) may
replace their previews only in spare output budget, without displacing other
selected groups. Record time labels mean the date of the utterance, not the
date of an appointment or handover. The
existing group owner keeps the unfinished tail outside the complete-group pool;
older user-only groups are not blanket-excluded. This is **lexical retrieval,
not semantic confirmation**. A resource-limited query may leave other verified
hits usable, explicitly labelled incomplete coverage; no hits plus a failed
query remains a failure, not an empty history. Source changes and corruption
still reject delivery.

Set `recall_auxiliary_enabled: true` explicitly for keyword/time planning, then
candidate selection and summary. A missing, slow or malformed helper now falls
back to **unconfirmed lexical excerpts**. A valid empty plan or selection stays
empty. A failed selector reuses the one verified candidate pool; it does not
open a second search budget. The original question and a qualifying previous
subject take query slots before extra planned synonyms. The
switch concerns only question-driven recall; rolling continuity summaries are
unchanged. See [the donor mapping and verification record](RECALL_QUALITY.md).
Selected installations and target readback are tracked separately in the
private Assembly; loading this source alone is not deployment evidence.
The recall shares the 2,048-token overlay output ceiling with any rolling
bridge, and the existing final-provider budget guard remains authoritative.
Auxiliary input is bounded by `source_token_limit`; each native query has a
50-ms SQL progress deadline and at most 64 hits. These are work limits, not
exact tokenizer or hard I/O wall-clock guarantees.
FTS candidates use native newest-posting order rather than scoring every
matching physical clone; relevance is decided over the admitted complete groups.

This is automatic question-driven request delivery, not merely permission to
use a search tool. The opt-in auxiliary mode adds semantic selection. Neither
mode is embedding similarity search
or a promise to find every paraphrase: for named-topic searches, native keyword candidates remain the
retrieval ceiling; optional date filtering applies to those bounded candidates.
Complete Latin names are scored as identifiers: `ZK7` does not earn literal
credit inside `AZK7Pro` or `ZK7-R1`; no invented aliases are added.

For a topic-free calendar recap such as `回顾2026年8月的聊天` or `昨天聊了什么`,
the candidate instead reads the existing verified group timeline: at most four
complete groups per page, in chronological order, without top-K keyword pruning
or recall model calls (in either auxiliary mode). These are original excerpts,
not a full transcript. A visible completion marker distinguishes one page from
the whole frozen time range. `继续回顾` / `下一页` resumes only a page with a
verified physical-delivery receipt in the same visible dialogue; preparing a
page or a failed request does not advance it. Budget-omitted groups remain next.
Normal tail appends and plugin-manager reload preserve continuation; source
rewrites invalidate it. A changed topic or rewritten/compacted visible dialogue
requires a fresh explicit date-range question rather than guessing an old cursor.
Calendar boundaries use the supplied `reference_at` timezone (the default
runtime clock is UTC); an event-date question such as `12月6日的安排` remains
a content search, not a filter on when that arrangement was discussed.

There is no transcript copy, new search tool, background whole-history summary
or persisted recall body. Selected source IDs/hashes are recorded only after
verified post-settlement. Recall-only delivery never CASes a checkpoint or
advances retirement. Empty lexical searches, unproven, failed or over-budget recall leave the
native request / valid rolling bridge intact. `/continuity-status` distinguishes
`selected`, `lexical_fallback`, `empty`, `failed`, a missing search seam, and
the auxiliary switch. A fallback reason is not evidence of delivery.
With the switch off there are zero recall model calls. With it on, lexical planning
adds one bounded auxiliary call per new indexed turn; nonempty candidates can
add a second, besides any existing rolling summary. Retries reuse the frozen plan;
next lexical turns plan afresh. Natural relevance and live latency still need a canary.
Both recall auxiliary calls share `summary_timeout_seconds`, rather than each
adding a fresh full timeout. Up to one second (at most one quarter of the
timeout) is reserved for the existing lexical path. Only verified physical
delivery can earn a receipt, including when excerpts replace a failed helper.
Additive correction 19 keeps streamed-value proofs subordinate to real
canonical members: a rewound giant row remains on disk but creates neither
member nor child proof; restore/redo revalidates it normally. It does not
change recall, checkpoint retirement, foreign keys or byte/time budgets.

This is a **0.20.5 compatibility-lane source candidate**, not a deployed release
or a requalification of the separate accepted 0.21.3 lane. Scope, test commands,
resource measurements and rollback procedure are in
[LONG_HISTORY_IMPLEMENTATION.md](LONG_HISTORY_IMPLEMENTATION.md).

The full-prefix reader additionally caps encoded message-column bytes at
`max_full_prefix_bytes` (default 4 MiB), before transferring rows or calling
the host decoder. The row probe, byte probe and fetch share one short host
read snapshot. API content, tool calls, reasoning and display metadata count
toward this budget, including compacted clones. An unavailable source never
loads its checkpoint. Stored checkpoint plus prefix-ID JSON is limited by
`max_checkpoint_bytes` (default 1 MiB), on both read and publication; an
oversized existing checkpoint is left intact. These are serialized-payload
budgets, not absolute Python RSS ceilings. See `RESOURCE_GUARD.md` for the
full-chain benchmark and the remaining long-history work.

The metadata file is claimed by one plugin owner before any Continuity table is
created. Registration/store initialization rejects Hermes canonical tables,
foreign owners, and unclaimed nonempty SQLite schema rather than mixing stores.

The `canonical-source.v2` service uses bounded physical reads, follows
compression lineages from ancestor to tip, and blocks the whole window on
ambiguous source history. Consecutive plain-text user rows are merged with the
same double-newline rule as Hermes's provider replay; the first following
assistant closes that dialogue group, and later visible assistant rows become
typed proactive-assistant groups. API-only scaffolds and host metadata never
become source material, while an unverified assistant at the start of a full
session still fails closed. Every group carries one closed source class:
`human`, `scheduled`, `internal`, `delegated`, `tool`, or `unknown`. Wakeups qualify as scheduled
only when the durable user row carries host-proven wakeup provenance; an
arbitrary platform label is not enough. Response bodies exist only in the
synchronous in-process response; service traces and receipts remain body-free.
Consumers may request a closed subset through `allowed_source_classes`.
Clearly classified but disallowed groups are counted and omitted before their
bodies cross the service boundary; source ambiguity still blocks the complete
window. Hermes CLI, TUI, browser, desktop and dashboard tags are human inputs.
An owner-operated custom frontend must be listed explicitly in
`additional_human_sources`; unknown tags are never guessed to be human.

`/continuity-status [session_id]` reports process-private attempt counts,
expiry/cap state, context-window provenance, the final-body estimator's
confidence class, checkpoint publication outcomes, and unsupported host paths.
The host estimate covers messages/input, system/instructions, tools and image
allowances with a 15% + 64-token margin, but it remains a heuristic rather than
an exact tokenizer upper bound. The status output contains no bridge or
transcript body. Session status reads checkpoint metadata only, never its
JSON: `stored_unvalidated` means present, not proven reusable;
`byte_limit_exceeded` means it cannot be loaded within the configured budget.
Source/checkpoint validation remains on the request path.

`api_mode=codex_app_server` is unsupported in v1 and is left unmodified. MoA
prepared requests are currently transport-ambiguous and therefore never
publish a checkpoint or delivery receipt.

## Compatibility

The reviewed host baseline and additive host seams are:

- Hermes upstream release: `fcbd1076a93841fa88855acce810e342a5b78101`;
- owner overlay: `c7c36f36ccee592a96f90e8acd9c6401808a02ad`;
- PluginLlm finish reasons: `201fe7756c57c35aaed9af8e9886e10ff4d25cfe`;
- sequential request middleware and `hermes.middleware.v2`:
  `b7fac683859f5997b4cc63a951078b99c209abbc`;
- profile-scoped plugin services:
  `22dd21241f3628e0d25b808012f07874d45310d4`;
- bounded SessionDB time-window reads:
  `20b7b9a3b4f66871686503f222e39f4c55a058a5`;
- final provider-body transport truth and `hermes.transport.v1`:
  `81f8fa21167b1fcd3929b27ee172b6cf7a94ec21`;
- closed finish-state truth across auxiliary/provider adapters:
  `5e1b05f04b193ade4eb16fb28f29198b0ee672a3`;
- host-resolved context provenance, final provider-body filtering, and
  `hermes.transport.v3`:
  `7a5c6ca23b544d73fb37a3a1c7d8b08d1a82938c`;
- verified durable wakeup provenance:
  `7c183e81832c81e29f6d095a15bb7c8cd080ee5c`;
- installer manifest-v2 alignment:
  `113b4ab5285f92a1013c6a494eb33260a7f70140`;
- joint plugin Doctor:
  `969cf5bdbc3a110e475c02ed8e4ee84f64be32ed`;
- shared request overlay ownership, scoped proof, and final-budget disposition:
  `ccd7bf350ca54a44b7351904e079f5ffdb64eec0`;
- host-accepted overlay dispositions, zero-filter provider-body estimates, and
  no byte-derived ownership reminting:
  `5a680e5e38625fb3275b4bf6973a40d089ec11a7`.

Apply the twelve ordered patches in [`patches/`](patches/) to the compatible
Hermes core. The first eight are runtime prerequisites, the next two align
the official installer with manifest v2 and let Doctor load dependency sets in
one initialized temporary profile, and the final two own generic
request-overlay carrier/proof behavior and host acceptance. They are generic
host capabilities, not plugin-specific monkey patches. Registration fails
visibly if a required runtime schema or API is absent.

The order is: `plugin-llm-finish-reason`, `request-middleware-v2`,
`plugin-service-registry`, `bounded-session-message-reads`,
`provider-transport-truth`, `closed-finish-state-truth`,
`final-provider-budget-controls`, `verified-wakeup-provenance`,
`installer-manifest-v2`, `joint-plugin-doctor`, `request-overlay-proofs`, then
`request-overlay-acceptance`.

## Test

The default suite uses the Python standard library plus the shared overlay
module from the compatible Hermes tree:

```bash
PYTHONPATH=/path/to/patched/hermes \
python -B -m unittest discover -s tests -v
```

The adapter and middleware suites also contain optional real-Hermes integration
tests. Point them at a compatible checkout to exercise
`SessionDB.archive_and_compact` and the real middleware/hook registries:

```bash
HERMES_SOURCE_ROOT=/path/to/hermes \
python -B -m unittest discover -s tests -v
```

All committed fixtures are synthetic. Public GitHub Actions first replays the
twelve baseline patches from pure upstream `fcbd1076`, installs that host and
runs the overlay plus product suite on Python 3.11/3.12. Additive lanes apply
patches 13–17, native-search patch 18 and lifecycle correction 19, rerun retained contracts and
resource benchmarks, and exercise real `AIAgent.run_conversation` with question
recall and the pinned Global Hot pair. Providers and auxiliary responses in
this proof remain synthetic; it does not authorize production deployment.

## Current status

Blocks 1–3 are source-accepted. The additive streamed-value and question-recall
candidate extends Block 4 target qualification: the former crosses giant
canonical values, the latter can quote verified relevant groups without
claiming retirement past live holes. The original twelve-patch v2 path remains
full-history-proportional. This current candidate has not been installed,
enabled, deployed or naturally observed; see [`PROGRESS.md`](PROGRESS.md).

The extraction lineage and deliberate omissions are recorded in
[`PROVENANCE.md`](PROVENANCE.md). Security and privacy boundaries are in
[`SECURITY.md`](SECURITY.md). Hermes/Nous portions of the compatibility patches
retain their upstream notice in [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

## License

MIT.
