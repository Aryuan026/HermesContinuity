# Provenance

## 2026-12-16 optional recall failure handling

Read-only donor AsherieSystem `39c2874b029009355a3f0dedd1e53f5a54c890af`,
PR #836 (`fd4b94e2`): adapted `history_progressive_read.recall_history_for_question`,
the input checks in `question_recall`, and a bounded subset of the named-change
ordering in `_fallback_updates` / `history_appointment_sources`. The older
`ddfb1e9a` rolling compiler and its summary contract are not the question
recall owner and are unchanged. See [the verification record](RECALL_QUALITY.md).

Hermes keeps its own two-call JSON protocol, native search and group proof;
there is no Home store, cross-client cache, new model binding or tool import.

## 2026-12-01 bounded recall-evidence maintenance

Read-only donor release: `32db3acc3323e01bc24cb8bf75d6673599632221`.
This adapts three behaviors to the existing Hermes recall owner:

- `conversation_cache.py::_rank_history_candidates`, change `5f0d3a10`:
  multi-clause questions share weight across overlapping fragments; literal
  words keep their vote. Hermes retains exact Latin identifiers, primary/context
  interleaving and native admission; no single-character backoff is added.
- `history_progressive_read.py`, changes `1424569f` / `6829c63f` / `f0d019ce`:
  full-match time/place ellipses and explicit human-owned topic handoff.
  Quoted/hypothetical handoffs and bare-detail questions do not replace the
  preceding topic. No Warm hints or generated aliases are imported.
- The same owner's `048f46ae` / `1893059a` / `0ddacb9d`: selected short
  originals can use spare output room after all deliverable previews have been
  reserved. Hermes replaces, rather than repeats, a role-labelled preview with
  its whitespace-normalized complete visible group (at most 480 characters).
  The existing source proof remains authoritative. Donor JSON/ref packing and
  replay metadata are unnecessary for Hermes's whole-overlay budget guard and
  are not copied.

The utterance-time clarification follows request-contract change `42dae7c6`:
record timestamps are not appointment or handover dates. No source timestamp
is rewritten. Checkpoint formats, CAS, H13, native search, query/group limits,
output budget and optional auxiliary mode remain unchanged. The mother JSONL
store, revised tool protocols, Daily/Dreaming changes and product data are not
ported. Original extraction authorization, attribution and notices remain.

## 2026-11-15 current-question and reference-boundary maintenance

Read-only donor release: `5a5f77f1ef26c75fa85184ead5d7951c2e344b05`.
`afdae16cf3c71a6569596e1de5c757f3a1f919e1` keeps the original-query route
alongside contextual ranking; `15ad1b0016b8a72bc09838097d9cfb7c9ab56784`
retains explicitly quoted names when filtering weak words. Hermes adapts this
at native query packing, bounded group admission, ranking and excerpt anchors.
Its existing quoted-name extraction remains; no extra weak-word filter or
alias store is added. The three-query / 24-group / 4-MiB ceilings are unchanged.

`89d3f70f8d0aebb3d0d4fa133bbed0003ed6cd4d` supplies the reference guidance:
counts, objects, completion, time and speaker confirmation cannot be merged
indiscriminately. Original passages and role labels remain unchanged. This
guidance is not semantic verification or an instruction about personality.
The donor's JSONL cache and Dreaming archive changes are not copied into the
SQLite owner. Checkpoint formats, CAS, source proof and budgets are retained.

## 2026-10-23 recall-quality adaptation

The owner authorized tracking and absorbing the private AsherieSystem mother's
effective bucket recall changes, before further Hermes version migration.
The inspected remote release branch was
`codex/global-hot-h1-h2-20260816@9e4ca4bd82c9cd1f5293193f5d14bb8d22a59b3e`.
`recall.py` adapts `_extract_query_terms` and bounded BM25-style ranking from
`services/home/app/conversation_cache.py`, contextual lexical discovery and
original-role passage allocation from `history_progressive_read.py`, and
sentence/ellipsis handling from `warm_memory/search.py::_render_query_excerpt`.
Relevant changes are `b6f62215`, `51339182`, `b276dcf3`, `936f5fcc`, `68cb5f1e`
and `98252ba7`. They are adaptations, not an unchanged donor algorithm.

Hermes retains native search grammar, canonical group hydration, H13, source
validation and physical settlement. Query packing, partial resource-limited
search coverage and native search grammar adaptation are Hermes-specific
integration work. No private source data, vocabulary, production config or
mother memory owner is copied.

The owner subsequently approved two bounded adaptations from merged PR #388,
inspected at release `26681d182337b24a645cc8ce3353e56a54acb45d`:
`history_progressive_read.py::_is_history_reference` supplies the full-match
subjectless-follow-up grammar, and
`conversation_cache.py::_extract_query_terms` supplies event-date content keys.
They extend the existing query builder only. Hermes native search continues to
own date punctuation/routing; the existing `reference_at` upper bound remains.
No donor temporal engine, relative chat-date filtering, Warm admission gate or
other memory owner is ported. The optional auxiliary planner is unchanged.
The original extraction and license notices below remain.

## 2026-10-26 identifier and calendar-page adaptation

After inspecting release `68593c64dbf94c3db64b1a73de13927431601921`, the owner
approved two further behaviors from mother PRs #392 / #425. `recall.py` adapts
the complete Latin identifier grammar (`[a-z0-9]+(?:[-_.][a-z0-9]+)*`), using
the same match positions for ranking and excerpt anchoring. It does not port
an alias/association store or give partial names literal credit.

`temporal_recall.py` retains the pure calendar grammar and helpers from
`services/home/app/temporal_recall.py`, including Chinese dates, spans,
conversation-versus-event time and topic-free recap routing. The unused packet
renderer is omitted; day-end precision is adapted from milliseconds to SQLite
microseconds. Timezone comes from the caller, not a new user-profile resolver.
This explicitly supersedes the previous increment's no-temporal-engine scope
only for topic-free calendar recaps; event dates remain lexical content keys.

Hermes-specific integration uses `ContinuityHistoryIndex.read_timeline` over
the existing body-free group positions and canonical source-prefix proof.
Frozen bounds, page position and context fingerprint travel in existing receipt
hashes/counts only after verified post-settlement. This is an adaptation of
the donor's bounded timeline/omission contract, not a copy of its JSONL scanner,
cursor wire format, Warm owners, UI, model summaries or memory service.
The original owner-authorized extraction, attribution and license remain.

Hermes Continuity is an owner-authorized extraction from the private
AsherieSystem revision
`ddfb1e9aeb7c6f7797912e959a0970c621875c83`. The extraction preserves the
tested Thread Continuity algorithms while replacing Asherie-specific storage,
surface routing, and service wiring with narrow Hermes host seams.

The Hermes compatibility lineage is:

- upstream Hermes 0.20.5: `fcbd1076a93841fa88855acce810e342a5b78101`;
- reviewed owner overlay: `c7c36f36ccee592a96f90e8acd9c6401808a02ad`;
- generic PluginLlm finish-reason seam:
  `201fe7756c57c35aaed9af8e9886e10ff4d25cfe`, also exported as
  `patches/hermes-0.20.5-plugin-llm-finish-reason.patch`;
- sequential request middleware and `hermes.middleware.v2`:
  `b7fac683859f5997b4cc63a951078b99c209abbc`;
- profile-scoped service registry:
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
- shared request overlay ownership and proof:
  `5a680e5e38625fb3275b4bf6973a40d089ec11a7`.

The exported patch SHA-256 values, in application order, are:

1. `7e46190001282848025f65cf7916c3bc9c00dba998755cc465d57303c61a7eee`
2. `c23622949a7db978ff55ac1b72c02825dbcbe9829ea5aec1e672a5d1e8077ab9`
3. `68842a05eaa1eb57ec3cdbf615bae1e6f90a8219cbcc5ba9bc43df5a6a170b2c`
4. `1265304580e505908f5a8af4fcb19b53652ca650fcc766319d6b859c73f05aae`
5. `6be7bad538228bbc48100eb04aa02a45edf07d961b9a7af548c5a66494bfd3d6`
6. `338105b9aaaebd99a6ce267044818495951ec9e46293f98ee61cf3f62cce9a19`
7. `70d2362cbb15b4e8adce356762e1d7c23e705f3bf5e1ca0a901268ff8109f49b`
8. `6b17af93fe29aa1b4fd7ac789dacc3443747e381a1c8bbf1329862e3027b37cb`
9. `f8130812abc94488149be8e196473333465842f01028a0ab30ebdda983a49e4c`
10. `99b4847dc3af412f6a0696735021d8ee0a33f6364bab93c426c12f36332e2cfb`
11. `f3e70e70b0811beb390ef034d1c080497724f3061d93c83ae0329bdd7547f2c6`
12. `ee52adf371717dc4529ddc6d9b678db92214afb3146393c695cdf45b617addd3`
13. `1791c7a384b96d7b4e299334bd5b36c9ca20065e3e262e16aae0309ae9e5cfeb`
14. `b7e388fcf5ffefbe4b3665974d0fa1ab6a2b4a425986df2a6de0254d4dde91f3`
15. `77aa8db643df87618413ec3c86333790ef53dc219fa8d70b82d2b797c880f0c5`
16. `a6c726f18cd7fdb49b95c2a843e6d2e90f0ea383f324be897a6aca00f7eb46cc`
17. `60a6332287346b4ef217efd76fc16a297e3267a6bac2fcfbed605009d7e6f41e`
18. `89d5866af9e8de1e4964f39721068e080523990f248f650044c58d2d5d26f2b4`
19. `fe6a6c691d2a3dc0de4ee54dacc3dc8423e5514c681383d313a12ea783e60ecb`

Patch 13 (`hermes-0.20.5-incremental-history.patch`) is the additive Block 3
canonical journal/index seam. It is exported from compatibility-host commit
`60a36dda4387db20ce5777ead59e7a308672b061`, tree
`f800b2dd1698f93138404535a350c8f08a873646`, whose parent materializes the
unchanged first twelve patches. Those original artifacts are not rewritten.
This is an implementation candidate on the named 0.20.5 lane, not a port to
0.21.3 or a selected deployment artifact.

Patch 14 (`hermes-0.20.5-history-value-guard.patch`) appends the
Block 3 correction surface: SQLite value limits before size probes and page
fetches, with borrowed connection limits and outer transactions restored.
Compatibility-host commit `a488b6ebf46765a7323bb3e862bcbb77bccbd172`, tree
`fa9a9030295b769c0e391ca860e3ebe1cd1e3b46`, is a direct child of the patch-13
host above. The original thirteen patch artifacts remain byte-identical.
The owner relayed Block 3 source acceptance at `191853bf`.

Patch 15 (`hermes-0.20.5-history-quantum-progress.patch`) is the Block 4
target preparation-granularity correction, host commit
`9364e363b0d57a17399972e0a094d55369e8fd41`, tree
`87846e90406265717a904fc7e0a581e41c032579`, a direct child of patch 14.
Building, resetting and physical-prefix finalization stop between complete
rows halfway through the existing quantum to leave time for legal cursor
publication; the original SQL deadline and rollback remain in force. This is
not a strict wall-clock guarantee or a change to source-validity, grouping,
checkpoint or provider contracts. Original fourteen artifacts are unchanged.
External review of this additional correction and target deployment are pending.

Patch 16 (`hermes-0.20.5-history-origin-recovery.patch`) is exported from host
`ff67db0d2fdf1a08c02aedccedb77f29a7549a24`, tree
`d9553785cda565b177b077f7784309bd116264cf`, a direct child of patch 15.
The shared Gateway replay helper preserves producer display metadata before
compaction. Indexed history restores a missing user-clone notification tag
only from its earlier archived explicit notification, after both complete raw
and decoded signatures match with that one field restored. Physical member
signatures and canonical message rows are not rewritten. Rule identity v2
invalidates old proofs and rebuilds their derived index with the existing
bounded worker; no checkpoint or database schema is changed. The first fifteen
artifacts, plugin compiler and Global Hot remain unchanged. This source
candidate is not deployed and does not establish whole-owner-history readiness.

Patch 17 (`hermes-0.20.5-history-streamed-values.patch`) is exported from
`e654daaa11d5f960b26edc40cabc58f44e7b53fc`, tree
`dadd41d44e0418d601c7d9c4bdf8267ca667fb7d`. Its direct parent is a local
materialization of the unchanged sixteen-patch tree `d9553785...`, not a claim
to reconstruct the original `ff67db0d` commit history. It adds cooperative
64-KiB SQLite value work, complete raw/semantic identity hashes, checksummed
body-free range descriptors and snapshot-validated deferred reads. No SQLite
connection or blob survives a preparation quantum. Only completed values
advance record proofs; captured same-row edits restart unfinished work, while
unrelated tail appends do not. Rule v3 invalidates older derived proofs.
The first sixteen exported artifacts remain byte-identical. Plugin adaptation
uses actual complete content hashes for identity and private descriptor sizes
only for admission; historical image pixels remain excluded only from summary
input. This is not a port to 0.21.x or a selected production artifact.

Patch 18 (`hermes-0.20.5-history-native-search.patch`) is exported from
`69baf5efd01de0b375cf58c37c8da668fba15677`, tree
`013ab213b91836df2cb9d2bf3854e2aea625520c`. The single exported diff spans
the generic seam, deterministic fixture, and owner-copy query-plan correction after patch
17's local materialization; it does not rewrite either local commit.
It reuses Hermes native search routing/grammar and returns
only bounded canonical positions under a verified domain token and SQL deadline.
It does not return snippets, decode neighboring bodies, repair FTS, create a
search store or register a tool. Native newest-posting order and the existing
winner index avoid domain-first rescans and global clone BM25 scoring. The
first seventeen artifacts are unchanged.
The owner-approved plugin adaptation selects complete verified groups for an
ephemeral question-driven request reference, independently of checkpoint
retirement. This new retrieval composition is not presented as an unchanged
donor algorithm: donor compiler/checkpoint selection and CAS are retained;
Hermes owns candidate search, and two bounded existing host auxiliary calls
plan keywords and select/summarize candidates. No donor source is modified.

Patch 19 (`hermes-0.20.5-history-value-member-lifecycle.patch`) is the narrow
`B4-GIANT-REWIND-01` correction, exported from host commit
`964c65abfe7b646dca284737e41f62c37d6324f6`, tree
`d212962d9c0a0a49000d1132fe9e5b68d739821a`, directly after patch 18's
`69baf5ef` materialization. The proof INSERT selects only the actual parent
member inside the existing preparation transaction. A legally rewound row
still advances the physical scan without creating a canonical member or
child proof. Restore/redo remains journaled and revalidates the real bytes.
Foreign keys, canonical rows, schema, budgets, compiler, checkpoints, CAS and
recall are unchanged. Seven actual-host subprocess cases cover plain and
encoded multimodal values, ordinary rewinds, active/compacted controls,
fresh-process reopen, rollback invalidation, restore and indexed rewind/redo.
The first eighteen artifacts remain byte-identical; this is not a deployment.

## Extraction matrix

| Decision | AsherieSystem donor | Hermes Continuity target | Treatment |
| --- | --- | --- | --- |
| Adapt | Retained recent-bridge selection, chunk planning/acceptance and checkpoint policy; current donor inspected at `ddfb1e9aeb7c6f7797912e959a0970c621875c83` | `checkpoint_v3.py`, explicit v3 paths in `context_compactor.py` / `thread_continuity_runtime.py`, `history_index.py` | Block 3 replaces full-history identity arrays with host-proven compact prefix descriptors and a bounded complete-group window. Selection, summary/chunk acceptance, current/raw non-retirement and budget helpers are reused; checkpoint v2 remains available on the original twelve-patch host. This is a representation/storage adaptation, not a new memory or search algorithm. |
| Retain | `services/home/app/context_compactor.py`: `_ThreadContinuityPhysicalOwnerSidecar`, `_content_to_text`, `_normalize` | `context_compactor.py` | Retained the physical-input authority used by compilation and checkpoint-candidate validation. The prompt-plan/fixed-selection capabilities were initially retained for donor parity, then excluded because the Hermes product has no finalizer registration or consumer. |
| Adapt | `services/home/app/context_compactor.py`: the continuity compactor section through `accept_summary_chunk_attempt` | `context_compactor.py` | Retained checkpoint v2, its nested retirement/recent-bridge v1 schemas, fold planning, physical-owner proof, summary/chunk planning, acceptance receipts, and bounded validation. Removed the top-level `thread_continuity_checkpoint.v1` builder, normalizer, legacy bridge projection, and physical-owner relation only after the body-free owner-store census found zero v1 rows and zero malformed rows across the known local and Tencent estate. Unexpected top-level v1 now fails closed and is never projected or migrated. |
| Retain | `services/home/app/thread_continuity_runtime.py`: live compilation, summary/chunk acceptance, and physical-input validation path | `thread_continuity_runtime.py` | Retained the compiler used by `ContinuityRuntime`. The fixed-prompt finalizer and token-watermark context-epoch planner were initially retained for donor parity, then excluded because Hermes registered no policy, configuration, caller, or result consumer for them. |
| Do not port | `services/home/app/thread_continuity_gateway.py`: linker validation/projection and capture trace functions | none | Initially retained for donor parity, later excluded from the Hermes product artifact because no production registration or consumer existed. Exact donor revision and symbols remain recorded here. |
| Retain | `services/home/tests/test_thread_continuity_compactor.py`, the production-compiler cases from `test_thread_continuity_runtime.py`, and the first five pure-algorithm cases from `test_thread_continuity_recent_bridge.py` | matching files under `tests/` | Ported live compiler behavior tests; removed tests that only exercised the unregistered context-epoch/fixed-finalizer paths. Asherie host token/cache helpers remain replaced with test-local equivalents. |
| Do not port | `services/home/tests/test_thread_continuity_gateway_carrier.py`: the five linker-only cases | none | Initially retained for donor parity, later excluded with the unregistered gateway/linker projection they tested. The donor revision and original case names remain recorded here. |
| Adapt | `services/home/app/conversation_cache.py`: `read_thread_continuity`, `read_thread_continuity_bundle`, `read_exact_thread_source`, `_thread_source_projection`, `_thread_source_group`, `compare_and_swap_thread_continuity`, and publish helpers | `hermes_adapter.py`: `HermesSessionAdapter`, `ContinuityMetadataStore` | Replaced JSONL/cache ownership with read-only canonical `SessionDB.get_messages` views and a separate derived-checkpoint/body-free-receipt SQLite store. Clone order/collision checks follow Hermes canonical semantics; transcript bodies are not copied. |
| Do not port | `services/home/app/hot_context/store.py`: `canonical_aliases` as a standalone helper for the linker-only projection | none | Initially adapted into `identity.py`, then excluded when its sole unregistered consumer was removed. Live canonical identity remains owned by the compiler and Hermes adapter paths. |
| Adapt | Asherie mouth preflight/transport integration around Thread Continuity | `runtime.py`, `__init__.py`, and the two `patches/hermes-0.20.5-request-overlay-*.patch` artifacts | Replaced Home/mobile/public-gateway carriers with a Hermes request-only projection, execution-stage proof, post-API CAS, and plugin registration. H11 moves generic carrier/proof/final-budget behavior into Hermes and deletes the plugin copy; Continuity retains only its marker, frozen current-user identity, checkpoint, and settlement policy. This is host integration, not a rewrite of the retained compiler. |
| Adapt | Hermes PluginLlm result boundary | `patches/hermes-0.20.5-plugin-llm-finish-reason.patch` | Adds generic finish-reason exposure needed to reject incomplete summaries. It is a Hermes core prerequisite, not plugin-owned monkey-patching. |
| Adapt | Hermes request middleware, service registry, bounded SessionDB read, transport truth, closed finish-state truth, final-body budget filtering, and wakeup provenance | the seven subsequent ordered patches under `patches/` | Adds generic host composition, profile-local peer services, physically bounded canonical reads, final provider-body evidence/filtering, provider-complete finish normalization, and an unforgeable durable wakeup sidecar. These seams contain no Continuity algorithm. |
| Adapt | Hermes plugin installation, Doctor lifecycle, and request overlay ownership | `patches/hermes-0.20.5-installer-manifest-v2.patch`, `patches/hermes-0.20.5-joint-plugin-doctor.patch`, and the two `patches/hermes-0.20.5-request-overlay-*.patch` artifacts | Reuses the runtime manifest-version authority in CLI/dashboard installation, lets Doctor load companion plugins in one temporary profile, and gives request plugins one shared carrier/proof/final-budget contract whose disposition is committed only after host acceptance. These are generic host seams, not Continuity exceptions. |
| Adapt | Asherie cross-mouth recent-source ownership | `hermes_adapter.py`: `ContinuityCanonicalSourceService` | Replaced Home cache/window ownership with a neutral, read-only, profile-local canonical service over complete Hermes dialogue groups. v2 adds a closed Hermes source classification instead of disguising all origins as donor `home_gateway`. The service exposes no Global Hot material schema and persists no bodies. |
| Do not port | `ConversationCacheStore` JSONL buckets, append/capture paths, recent/time-window query and ranking, query scoring, filesystem repair ledgers, and cache search/storage | none | Hermes `state.db` remains the only transcript archive; original sentences remain searchable through native `session_search`. |
| Do not port | `thread_continuity_gateway.py` Home/mobile/public-gateway preflight, transport reconciliation, `runtime_admin`, and capture-surface ownership | none | Those contracts belong to AsherieSystem surfaces and are not valid Hermes plugin APIs. |
| Do not port | Home service startup, Bridge/mobile/chatbox wiring, provider-cache ownership, and Asherie capture workers | none | The plugin registers only Hermes request/execution middleware and post-API/error hooks. |
| Do not port | Asherie memory-provider registration or any replacement compressor behavior | none | Hermes Continuity is neither a memory provider nor a compressor owner. |

## Storage and retrieval ownership

`HermesSessionAdapter` reads `content` from Hermes canonical rows and never uses
`api_content` as continuity material. The plugin database stores checkpoint
state, including the generated rolling-bridge body, plus body-free receipts.
It contains no copied canonical transcript, FTS table, or search index and the
plugin registers no search tool.

The profile-local canonical-window service returns bounded canonical bodies only
to a synchronous in-process caller. Its source revision covers request bounds,
session snapshots, stable identities, and content hashes. The service trace and
delivery receipts remain body-free; the separate checkpoint row persists the
generated rolling-bridge body as stated above.

Consequently, searchable exact history and original-sentence retrieval stay in
Hermes `state.db` and native `session_search`; the recent bridge is only a
bounded request carrier.

The compatibility patches retain the upstream Hermes/Nous MIT notice in
[`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

## Owner-authorized historical image representation trial

The donor summary prompt forwards multimodal source parts. This trial deliberately
adapts that provider-input representation at the owner's request: historical
pixels are omitted before summary/chunk estimation, copying and request hashing;
recorded dialogue and interpretations remain text. Canonical content, identities,
fingerprints, checkpoint/CAS ownership and current-turn attachments are unchanged.
All three retained prompt paths use the same projection rather than separate
image policies. The extraction lineage and notices above remain in force.

This is not a new vision, image-storage or numbering implementation. A recorded
save number is retained as dialogue, not promoted to a verified file receipt.
Missing interpretations stay missing; the actual folder-based save consumer and
bounded giant-value source/index path still require integration and validation.
