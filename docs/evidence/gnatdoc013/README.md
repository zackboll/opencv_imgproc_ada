# IMGPROC-GNATDOC-013 qualification

## Identities and authority

The clean feature worktree started from refreshed `origin/main`
`a777f331cda1a00dc00d5173206779dffd4721c4`, tree
`41c53efc6c0b03ab85c9527eb58186d644a8ed5c`. [PR #84](https://github.com/zackboll/opencv_imgproc_ada/pull/84)
was merged, and no PR was open at start. The delivered HEAD is identified by
the PR and its exact-HEAD review request (not by a self-referential commit hash
in this file). Production `src`, `cpp`, `tests`, manifests and GPRs are unchanged.

Official enhancer [v0.1.9](https://github.com/zackboll/ada-gnatdoc-enhancer/releases/tag/v0.1.9),
release ID `477662975`: annotated tag `e48e4b8f02c42ed3467663ec6c54c20ae9a56373`
(unsigned), peeled commit `39198ef71aa15b1b237c26742cd2bcf98d1ba008`, tree
`706f983f337fbb53949f264e2bad897f836d0610`. Git transport and the GitHub API
agreed on object identity. The release's technical provenance snapshot and
[maintainer publication authorization](https://github.com/zackboll/ada-gnatdoc-enhancer/pull/41#issuecomment-7609501905)
are separate; its recorded `publication_authorized: false` is not the release
authorization. The nine upstream merged-main jobs succeeded on
[run 48429834080](https://github.com/zackboll/ada-gnatdoc-enhancer/actions/runs/48429834080).

| Official asset | Bytes | SHA-256 |
| --- | ---: | --- |
| `ada_gnatdoc_enhancer-0.1.9-py3-none-any.whl` | 152297 | `62089381b58853a2737c53ad7c3207bc7b6e0e2ff4f006167faa357250e9d811` |
| `ada_gnatdoc_enhancer-0.1.9.tar.gz` | 6074760 | `d1bb5ff9772a7d8493babe14d3b9c828d951ef4c1842c5e2e5651457391535c2` |
| `release-provenance.json` | 1587348 | `7cce77b011ff627946106a216ad7e96a4274b5ab0c8f828958ca2ca756dfa02f` |
| `SHA256SUMS` | 300 | `4c61110d1348ef06041cdcde407bd5a1fc1d86d6ceff01536af1d1f3b2a5139c` |

Independently downloaded release bytes matched GitHub API sizes and digests and
SHA256SUMS. The independent archive audit checked 59 wheel RECORD entries; 53
packaged modules/assets matched both sdist and tagged Git blobs. All 1,858
non-generated sdist files matched tagged blobs; eight were expected setuptools
metadata. Verified installed module, distribution, launcher, optional renderer
payloads and CLI identity. No mandatory dependencies; the exact optional
`markdown-it-py` 3.0.0 and `mdurl` 0.1.2 hashes did not change. No sdist or
development checkout was installed. The audited `pin_source_view.py` has
SHA-256 `11ffacb2952670865440990c6dc48a165290ca32e5fdaf0f6fbdd2a947484630`.

## Baseline, disabled comparison and enabled delta

Fresh official v0.1.5 generation and v0.1.9 disabled generation used the
same indexed Core 0.5.2, Alire 2.1.1, GNAT 16.1.0, GPRbuild 26.0.0
(2026-04-15), GNATdoc 26.0.0 (20260415), and OpenCV 4.10.0. The full native
inventory is pinned in [the input evidence](../../source-native-bodies.json).
GNATdoc logs were empty in both runs. Source-derived inventory: one package,
329 sections (117 functions, 76 procedures, 105 types, 25 subtypes, 6 constants),
788 parameters, 117 returns, 265 literals and 96 components; 1,596/1,596
documented. [Baseline inventory](baseline-inventory.json) retains the operation
categories, complete profiles, native anchors, documentation requirements and
type-reference occurrences. [Publication comparison](publication-comparison.json)
records every baseline, disabled, enabled and pristine native digest.

With browsing disabled, 13/14 files matched; changing **only** the exact
`enhancer_version` literal restores byte identity for the remaining receipt.
`src/ada_gnatdoc_enhancer/__init__.py` in the tagged upstream diff supplies the
version; no presentation, CSS, JavaScript or documentation change is authorized
for this mode. The retained v0.1.1→v0.1.5 differential still passes its three
historical changes.

Turning on schema 2 changes the native package page by the exact stylesheet
reference and 330 specification / 7 body links, changes only the associated
metadata in the receipt, and adds exactly three files: two static source HTML
pages and `api/gnatdoc-source.css`. The feature comes from upstream `1b9ce77`,
`8added5`, `c1110f7`, and `de8444f`/`6d7dfc4`. The native index, navigation JS,
theme CSS, native CSS, landing page and five guides are byte-identical to v0.1.5.
All 350 local and 586 external API cross-reference occurrences (14 Core types),
all 55 authored links and all six examples retain their original destinations.

## Source scope and navigation coverage

The two pinned Git blobs are the already-public `.ads` (`ad0dc7ff1c27d5c27886e25091545b5355430eb4`,
7,182 lines) and `.adb` (`f8bcc0ee7594976e0867b4fce1ea5834b9c0d780`,
11,929 lines). Their exact SHA-256 identities and owner `OpenCV.Image_Processing`
are in the reviewed input manifest (digest
`33d50408d634270c0e91715a706c7f2a725035673be4e9eab452715cb64fe882`).
The reviewed scope includes the private specification section (line 7085 onward),
body helper declarations, algorithms and their internal import names. No separate
internal unit, C++ source, dependency source, generated configuration or artifact
is staged. The independent oracle checks complete source text and strictly
bounded markup rather than redacting tokens or accepting arbitrary HTML.

| Measure | Verified |
| --- | ---: |
| Specification navigation | 329/329 (100%) |
| Operation body destinations | 6/193 (3.11%) |
| Package source destinations | specification line 6; body line 22 |
| Expression completions | 1 linked, 6 omitted |
| Omitted body links: unsupported-or-unresolved-profile | 187 |
| Noncallables (types, subtypes and constants) | 136, no body links by design |
| Unexplained callable omissions | 0 |

| Supported operation | Specification line | Body line | Form |
| --- | ---: | ---: | --- |
| `Convert_Remap_To_Separate_Float` | 3544 | 6031 | ordinary |
| `Get_Contour` | 4880 | 7636 | ordinary |
| `Get_Hierarchy` | 4891 | 7643 | ordinary |
| `Get_Component` | 4999 | 7947 | ordinary |
| `Clone_GrabCut_State` | 6252 | 10339 | ordinary |
| `Histogram_Binning` | 6646 | 10759 | expression |

The [declaration-level report](source-navigation.json) records every native
anchor, normalized profile, source line, verified body line, and omission.
GNAT ALI coordinates independently identify exact defining tokens for all
193 completions. Only six destinations are also verified by the released
enhancer. In the omission inventory, 173 profiles use selected external type
marks, 107 have unsupported noninteger or nonliteral defaults, and 32 use
Standard marks the lexical resolver cannot establish without a staged parent;
counts overlap. None is an absent implementation. `Phase_Correlate` has two
separate native/specification destinations; both omit body links. The current
source has one `Gaussian_Blur` and one `Find_Contours` declaration, also
specification-only. No overloaded body pair is supported on this input.
Upstream follow-up: qualify Standard and dependency types from independent
non-published evidence for child units, and expand safe default-expression
matching. Keep output ownership restricted and do not weaken ambiguity rules.

## Hosted gate

The unchanged Core gate rejects [Core run 41549115123](https://github.com/zackboll/opencv_core_ada/actions/runs/41549115123),
deployment `7507096111`, commit `b4253d4af31f0bacd6c6e2828d4657a9842cb71e`:
`CORE_ARTIFACT_PROVENANCE: missing or duplicate artifact: github-pages`.
The API lists two surviving artifacts (review and diagnostics), not the Pages
artifact. The review archive's verified digest and its two referenced live
native pages agree with the source-derived 14 Core declarations; this permits
the local browser's assertions against real HTTPS, **not** full hosted
qualification. Do not bypass the missing artifact or accept a substituted
deployment. The PR workflow runs local source browser checks before that gate
and retains review/diagnostic artifacts. No feature branch or PR deploys Pages.

## Local and browser results

- Clean source-enabled rebuilds matched all 17 publication files byte for byte;
  repeated released enhancement preserved the API bytes. Independent site
  validation and the legacy parity classification passed.
- Library build passed; AUnit passed 1,178/1,178. The landing program and five
  developer-guide programs compiled and ran with assertions enabled.
- [Source Chromium](source-browser.json) passed 8/8 configurations (Chromium
  156.0.8078.4, 1280/390 pixels, light/dark, JavaScript on/off): 48 operation
  journeys, including two `Phase_Correlate` overloads per configuration;
  16 reciprocal operation journeys, plus package links, focused keyboard
  activation, native Back, bookmarks, clipboard fidelity and no off-site
  requests. [Baseline guides](baseline-guides-browser.json) and
  [candidate guides](guides-browser.json) each passed 8/8 configurations.
- The 11 source navigation test methods reject wrong release/environment,
  missing or unauthorized source files, altered evidence/hash/owner, wrong
  and swapped overload lines, fabricated body links, wrong correspondence,
  bad anchors, changed source text, corrupt highlighting and broken relative
  links. Offline HTTP and Pages archive controls also reject altered source
  entities. The existing release, documentation and Core controls remain.
- Broad discovery: 319 tests, initially 308 passes, 3 errors and 8 skips.
  All three errors passed targeted reruns in the required isolation: a fresh
  dedicated release-mutation environment and a clean checkout without build
  symlinks for the two shadow authority tests. Five skipped Core tests passed
  in the separate pinned Core Git witness (34/34 for that module). The three
  remaining skips are frozen R1-candidate census fixtures, not the current
  production oracle. The historical shadow's 10 tests also passed on the
  immutable historical consumer; this is not the separate full hosted replay.
- At PR opening, full hosted checks and the exhaustive local API browser
  replays were in progress. See the PR for subsequent exact-HEAD results;
  the main-only live qualification is not authorized before merge/deployment.