# GNATdoc documentation campaign progress

Persistent resumption record for the IMGPROC-DOC campaign: bring the public
documentation of `opencv_imgproc_ada` to the standard of `opencv_core_ada`.
Documentation only: no production algorithm, C ABI, Ada API signature,
manifest dependency or runtime behavior changes. Never infer that a PR merged;
check GitHub before starting a dependent phase.

## IMGPROC-GNATDOC-013 — specification and body source navigation

Started at `a777f331cda1a00dc00d5173206779dffd4721c4` after verifying PR #84
merged. See the [qualification record](evidence/gnatdoc013/README.md) and
[explicit pin-refresh procedure](documentation.md#explicit-sourcenative-pin-refresh).
The release comparison with browsing disabled was version-only. Enabled:
329/329 specification links; 6/193 body links, including one expression
completion; no native documentation or production code change. The independent
Core Pages artifact gate is unchanged. The current deployment's missing
`github-pages` artifact prevents full hosted qualification; a PR does not deploy.

## Identity

- Campaign starting Imgproc `main`:
  `0bcbaa064a4683f553e449837025d01b07bb2b45` (merge of PR #51, verified as
  `origin/main` on 2026-10-13; no open PRs; no documentation branches).
- Core reference `main`: `7bcdc3a1b130b8f51f2c97ac9f014578a281e64e` (merge of
  Core PR #74, developer guides; Core documentation workflow succeeded on it
  and `https://zackboll.github.io/opencv_core_ada/` serves it).
- Isolated layout (mirrors CI's two-checkout layout):
  - `/home/zboll/git/opencv/imgproc-doc/imgproc` — worktree, branch
    `feature/imgproc-doc-001-gnatdoc-pages`.
  - `/home/zboll/git/opencv/imgproc-doc/core` — detached Core worktree at
    `7bcdc3a`, the `../core` pin target.
  The canonical worktree `/home/zboll/git/opencv/imgproc` and every existing
  branch and worktree were left untouched.
- Tools: Alire 2.1.1; GNAT 16.1.0; GPRbuild Alire 26.0.1 (executable 26.0.0
  (2026-04-15)); GNATdoc 26.0.0 (20260415) installed by
  `alr install gnatdoc_bin=26.0.0` into `.doc-tools/gnatdoc-26.0.0`; Python
  3.13.5; system OpenCV 4.10.0. The `gnatdoc` on `PATH` is GNAT Studio's
  27.0w and is never used.

## Gate 0 baseline

- AUnit on `0bcbaa0` with Core `7bcdc3a` and OpenCV 4.10.0:
  `alr -n -C tests run` — 1129 run, 1129 successful, 0 failed, 0 errors.
- Hosted CI: PR #51 head `ba49c4f` Cross-Platform Bridge CI succeeded (run
  38483281136). The push run on `0bcbaa0` (run 38484337334) was in progress
  at the single inspection; not polled again.
- GitHub Pages is not enabled for Imgproc (API 404, no environments).
- A stale `alire/alire.lock` with an empty solution made the first local
  `alr -n build` fail to find `opencv_core.gpr`; deleting the generated
  `alire/` and `config/` directories (untracked, ignored) fixed it.

## Execution model (from 2026-10-13, user-authorized)

The user replaced "stop at each merge" with a stack of review PRs: each
phase branches from the previous phase's verified head, its PR targets the
previous phase's branch, and work continues immediately after the PR opens.
No PR is merged, auto-merge stays off, nothing is force-pushed, and Pages is
never deployed from a feature branch. Each PR body records its parent PR,
parent commit and phase-specific delta. If an ancestor merges, verify GitHub
state and reconcile downstream bases without rewriting published history.

Comment groups B to G were drafted in parallel by documentation agents in
isolated worktrees (`/home/zboll/git/opencv/imgproc-doc/agent-*`) from the
DOC-002A foundation commit `f576f4a`, each restricted to its declaration
list and verified with the build, GNATdoc, coverage, GNATformat and
comment-only checks; each draft is then reviewed, applied on its stacked
branch, regenerated and qualified there.

## Phase status

| Phase | Branch | PR (base) | State |
| --- | --- | --- | --- |
| DOC-001 infrastructure | `feature/imgproc-doc-001-gnatdoc-pages` | #52 (`main`) | Open; hosted CI success on `7e1279d` |
| DOC-002A coverage foundation, groups D and H | `feature/imgproc-doc-002a-coverage-foundation` | #53 (DOC-001 branch) | Open; head `859e66a` (tested `6a72ef3`) |
| DOC-002B group A filtering | `feature/imgproc-doc-002b-filtering` | #54 (DOC-002A branch) | Open; head `4d6f7f0` |
| DOC-002C group B morphology | `feature/imgproc-doc-002c-morphology` | #55 (DOC-002B branch) | Open; head `8c3feb6` |
| DOC-002D group C color | `feature/imgproc-doc-002d-color` | #56 (DOC-002C branch) | Open; head `bba9821` |
| DOC-002E group E contours and drawing | `feature/imgproc-doc-002e-contours` | #57 (DOC-002D branch) | Open; head `a465211` |
| DOC-002F group F histograms | `feature/imgproc-doc-002f-histograms` | #58 (DOC-002E branch) | Open; head `56e9720` |
| DOC-002G group G Hough and matching | `feature/imgproc-doc-002g-matching` | #59 (DOC-002F branch) | Open; head `0cd4817`; zero warnings, 1,512/1,512 |
| DOC-003 theme, highlighting, type links | `feature/imgproc-doc-003-presentation` | #60 (DOC-002G branch) | Open; head `910fb21` |
| DOC-004 operation browser | `feature/imgproc-doc-004-navigation` | #61 (DOC-003 branch) | Open; head `54a6fbe` |
| DOC-005 guides and final audit | `feature/imgproc-doc-005-guides` | DOC-004 branch | Qualified locally (see final audit) |

GitHub Pages remains disabled (external administrator action).

## Feature-parity matrix (Core `7bcdc3a` versus Imgproc)

The right-hand column records the DOC-001 starting point; every "DOC-00x"
entry has since been delivered by that phase (see its checkpoint), and the
final state is summarized under "Final audit".

| Capability | Core source | Imgproc after DOC-001 |
| --- | --- | --- |
| Pinned generation with version gates | `scripts/generate_docs.sh` | Adapted; adds `../core` checkout gate |
| Public/internal GPR split | `docs_api.gpr`, `docs_internal.gpr` | Adapted; also excludes `opencv_core.gpr` via `OpenCV_Core'Project_Dir` |
| Partial-generation detection | `generate_docs.sh` grep | Same |
| Declaration-identity warning comparator | `scripts/compare_gnatdoc_warnings.py` (26 tests) | Adapted: identifier lists, 200-line spans, whole-identifier literals, `--fail-on-removed` ratchet (36 tests) |
| Warning baseline | empty (0) | 1,357 identities (target 0) |
| Site validator | `scripts/validate_docs.py` (195 packages, phrase probes) | New: exact file inventory, source-matched sections and overload profiles, link/anchor/active-content checks |
| Validator mutation tests | via feature-specific tests | `scripts/test_validate_docs.py` (synthetic + generated site, 35 tests) |
| Landing page | `docs/index.html` (themed) | `docs/index.html` (unstyled until DOC-003) |
| Compiled landing example | `docs/example.*`, local only | `docs/example.*`, compiled and run in CI |
| PR artifact, diagnostics, main-only Pages | `.github/workflows/documentation.yml` | Adapted to the two-checkout layout |
| Deterministic regeneration check | CI `diff -r` | Same |
| Theme and viewport metadata | `install_gnatdoc_theme.py`, `docs/assets/gnatdoc-theme.css`, `presentation.json` | DOC-003 |
| Ada highlighting | `highlight_gnatdoc_ada.py` | DOC-003 |
| Type cross-references | `link_gnatdoc_types.py`, `type-crossrefs.json` | DOC-003; needs Core-site package links |
| Generic-instance summaries | `enhance_gnatdoc_instances.py` | Not applicable: no public generic instantiations or tagged types |
| Searchable navigation | `enhance_gnatdoc_navigation.py`, `gnatdoc-navigation.js` (package-level) | DOC-004; operation-level design required |
| Browser qualification | `test_gnatdoc_*_browser.cjs` (external Playwright) | DOC-004 |
| Markdown guide renderer | `render_gnatdoc_guides.py`, `docs/requirements.txt` | DOC-005 |
| Developer guides | five `docs/*-guide.md` | DOC-005 |
| Overload-specific rendered-text checks | `validate_docs.py` tables | Seeded (Phase_Correlate); extended per DOC-002 group |

## Initial GNATdoc inventory (`0bcbaa0`, pinned tools)

One public package, `OpenCV.Image_Processing`; 3 HTML pages (landing, native
index, package page). No internal or Core package is published. 1,357
warnings, all in `opencv-image_processing.ads`:

| Message | Count |
| --- | ---: |
| parameter not documented | 747 |
| enumeration literal not documented | 256 |
| entity not documented | 157 |
| return value not documented | 115 |
| component not documented | 82 |

1,353 concern published declarations; 4 concern the private-part function
`Boundary_Equal` (entity, two parameters, return), which GNATdoc warns about
but does not publish. One entity warning is the undocumented package itself.

Declaration coverage, derived from the comparator's declaration index and the
mapped warning identities:

- 314 visible-part declarations, each with exactly one native section:
  184 subprograms (114 functions, 70 procedures), 99 types, 25 subtypes,
  6 constants. 142 distinct subprogram names; 28 are overloaded (70
  declarations).
- 159 declarations have a rendered leading comment; 155 have none (69 types,
  43 functions, 22 subtypes, 18 procedures, 3 constants).
- 36 declarations are warning-free (30 types, 3 subtypes, 3 constants). No
  subprogram is fully documented: 123 commented subprograms lack `@param`
  and/or `@return`. The specification contains no GNATdoc tags.
- 338 members are undocumented: 256 enumeration literals and 82 record
  components, including the discriminants `Corner_Dead_Zone.Enabled` and
  `Optional_Contour_Index.Present`.

Rendering defects found in the current comments (Phase 2 work):

- 18 of 177 visible-part comment blocks never render: trailing comments after
  their declaration (for example the 19-line Color_Conversion notes, YUV/Bayer
  output notes, the color-map version note) and section preambles separated
  from the next declaration by a blank line (drawing in-place semantics, Hough
  detection and evidence, segmentation, EMD and histogram banners).
- Trailing comments that directly precede the next declaration are attached
  to that declaration, e.g. the Phase_Correlate notes follow
  `Phase_Correlation_Result`; each such association must be reviewed.
- Six emphasis spans swallow `*` products in four sections: Blend_Linear
  (2), Match_Template (2), Refine_Corners_Subpixel and the first
  Update_Running_Average overload.

Warnings per functional group, derived from the actual declarations:

| Group | Declarations | Subprograms | Warnings |
| --- | ---: | ---: | ---: |
| A Filtering, kernels, derivatives, pyramids, blending | 51 | 29 | 194 |
| B Threshold, morphology, distance, flood fill, segmentation | 62 | 40 | 264 |
| C Color conversion, YUV, Bayer, color maps | 24 | 12 | 189 |
| D Geometry, resampling, remapping, subpixel patches | 24 | 16 | 102 |
| E Contours, connected components, drawing, text | 43 | 25 | 205 |
| F Histograms, accumulation, integral images, EMD | 60 | 41 | 209 |
| G Hough, generalized Hough, template matching | 34 | 13 | 131 |
| H Phase correlation, Hanning windows, corners | 16 | 8 | 58 |
| Package description and private `Boundary_Equal` | — | — | 5 |

## Current commands

```sh
cd /home/zboll/git/opencv/imgproc-doc/imgproc
python3 -m unittest discover -s scripts -p 'test_*.py' -v
sh scripts/generate_docs.sh
python3 -m unittest discover -s scripts -p 'test_validate_docs.py' -v
alr exec -- gprbuild -P docs/example.gpr && obj/docs-example/example
```

## Checkpoint log

### IMGPROC-DOC-001 — generator, diagnostics and Pages foundation

Branch `feature/imgproc-doc-001-gnatdoc-pages` from `0bcbaa0`.

Qualified locally on the branch content:

- Negative-first: the four new comparator shape tests failed against the
  verbatim Core comparator (`declaration signature did not terminate`,
  `ambiguous or missing component`, unmapped identifier-list object); the
  ratchet tests failed before `--fail-on-removed` existed; the validator test
  module failed before `validate_docs.py` existed.
- `python3 -m unittest discover -s scripts -p 'test_*.py'`: 71 tests pass
  (36 comparator, 35 validator including 8 on the generated site).
- `sh scripts/generate_docs.sh`: 1,357 warnings, delta 0 added / 0 removed;
  validator: 1 public package, 3 HTML pages, 314 declaration sections (184
  subprograms); all local links and anchors resolve.
- Repeated generation is byte-identical (`diff -r`).
- `docs/example.adb` compiles with `-gnat2022 -gnata -gnatwa -Werror` and runs;
  a scratch copy with a false assertion fails, proving assertions are active;
  GNATformat 26.0.0 leaves it unchanged.
- actionlint 1.7.12 and ShellCheck 0.11.0 report nothing for the workflow and
  the script; `sh -n` passes.
- No file under `src/`, `cpp/`, `tests/`, `alire.toml` or the production GPR
  projects changed. AUnit evidence above (1129/1129) is for the unchanged
  library sources and was not rerun after the documentation-only changes.

PR state, hosted CI and the exact tested commit are recorded in the PR body
and in the next checkpoint entry once verified on GitHub.

Known limitations:

- Pages is not yet enabled; a repository administrator must select
  **Source: GitHub Actions** and restrict `github-pages` to `main` before the
  first main deployment can succeed.
- Documentation CI resolves Core from `main` at run time, like the
  cross-platform workflow, so the Core SHA is logged rather than pinned. Core
  sources affect name resolution only; Imgproc output is validated per run.
- The native index check reproduces the pinned GNATdoc 26.0.0 serialization;
  any generator change fails closed until requalified.

### IMGPROC-DOC-002A — coverage foundation, groups D and H

Branch `feature/imgproc-doc-002a-coverage-foundation` from DOC-001 head
`7e1279d`; PR targets `feature/imgproc-doc-001-gnatdoc-pages`.

- `scripts/check_doc_coverage.py` (+ 21 tests): source-derived inventory of
  1,512 items (package, 314 declarations, 745 parameters, 114 returns, 256
  literals, 82 components/discriminants); non-trivial rendered text per item;
  attachment of every visible-part comment block; ratchet baseline. Its
  real-site test failed first on the 22 attachment defects it was written
  to catch (18 detached blocks, 4 emphasis-mangled formulas).
- `scripts/check_comment_only.py` (+ 6 tests): declarations unchanged.
- GNATdoc 26.0.0 findings (scratch experiments): code spans and indented
  blocks render `*` literally, `\*` is not an escape; tag text continues over
  lines; a package description may be the first block inside the package
  (needed because GNATformat separates a leading comment from `package`);
  `@exception OpenCV.OpenCV_Error` is split at the dot, so use
  `@exception OpenCV_Error`; long enumeration snippets are elided with `…`.
- Repairs: package description (conventions plus the drawing, Hough and
  segmentation preambles), the 19-line Color_Conversion notes and 11 YUV,
  Bayer and color-map notes now lead their declarations, banners removed,
  four formulas use code spans or an indented block, private
  `Boundary_Equal` documented.
- Groups D and H fully documented (40 declarations; agent draft reviewed and
  spot-checked against the body, shim and source reviews). Corrections: the
  warps and Resize write Destination directly (OpenCV may reuse its storage),
  not "always replace"; Remap and Warp_Polar publish privately; Linear_Exact
  is rejected by warps, remaps and Warp_Polar; nearest-only fixed maps round
  rather than truncate; the garbled Refine_Corners_Subpixel sentence was
  rewritten (empty sources rejected; Float32 sources scanned for finiteness
  even with no corners).
- Warnings 1,357 -> 1,184; coverage 159 -> 328 of 1,512 items.

### IMGPROC-DOC-002B — group A filtering

Branch `feature/imgproc-doc-002b-filtering` from DOC-002A head `859e66a`.

- 51 filtering, kernel, derivative, edge, pyramid and blending declarations
  documented (agent draft reviewed and spot-checked). Each Destination states
  its model: direct native output for the native filters, Canny, Sobel,
  Scharr, Laplacian, Pyramid_Down and the natural Pyramid_Up; private
  publication for the explicit-size Pyramid_Up and Pyramid_Mean_Shift_Filter.
- Corrections: Gaussian_Blur, Laplacian and Canny_Edges write Destination
  directly (not "replaced"); Sobel in place only with Same_Depth (Sobel,
  Scharr and Laplacian have no alias check); Get_Gabor_Kernel's
  self-contradicting reversal sentence; Squared_Box_Mode had no comment of
  its own (its trailing comment documented Squared_Box_Filter).
- The package-wide Region convention was too strong: native filters pass a
  Region to OpenCV as a submatrix without BORDER_ISOLATED, so border
  extrapolation may read parent pixels. The convention now says so, and
  isolation is stated per operation where it exists.
- Checker fix (negative-first test): list markers inside an indented code
  block are verbatim, not stripped.
- Warnings 1,184 -> 990; coverage 328 -> 522 of 1,512 items.

### IMGPROC-DOC-002C — group B thresholding, morphology, segmentation

Branch `feature/imgproc-doc-002c-morphology` from DOC-002B head `4d6f7f0`;
documentation commit `86e7c64`.

- 62 declarations documented: thresholds, structuring elements and every
  Erode/Dilate/Apply_Morphology/Hit_Or_Miss overload, distance transforms,
  flood fill, Watershed and GrabCut. Direct native output for thresholds and
  morphology; fresh owning results for distance transforms and structuring
  elements; in-place mutation for Flood_Fill images and masks and Watershed
  markers; GrabCut refinement works on private clones committed on success.
- Corrections: Constant_Border uses Border_Value (OpenCV's neutral value
  only by default); misattached custom-kernel, anchor, GrabCut model and
  structuring-element comments redistributed; Apply_Adaptive_Threshold also
  requires a finite Bias.
- Warnings 990 -> 726; coverage 522 -> 786 of 1,512 items.

### IMGPROC-DOC-002D — group C color

Branch `feature/imgproc-doc-002d-color` from DOC-002C head `8c3feb6`.

- 24 declarations documented. Color_Conversion keeps the recovered notes and
  documents every one of its 86 literals (source and destination layout,
  depth restriction) from `Required_Color_Channels`, `Color_Depth_Policy` and
  the shim's conversion table. Convert_Color and both Apply_Color_Map
  overloads publish a private result; YUV and Bayer functions return fresh
  owning storage from independent snapshots.
- Corrections: the Bayer bilinear fallback below 8 pixels applies to
  Variable_Number_Of_Gradients only (4.1/4.10 decode every pattern and order
  as BGGR/BGR there, 5.0 honors them); BGR565/BGR555 and premultiplied
  selectors accept UInt8 only; Ada and the shim both enforce even YUV422
  widths.
- Unverified by tests (documented from names and OpenCV conventions): XYZ,
  YCrCb, YUV, Lab and Luv channel order; 16 of 20 color maps described only
  by their native constant.
- Warnings 726 -> 545; coverage 786 -> 967 of 1,512 items.

### IMGPROC-DOC-002E — group E contours, components, drawing

Branch `feature/imgproc-doc-002e-contours` from DOC-002D head `bba9821`.

- 43 declarations documented, including both Draw_Contours and Fill_Contours
  overloads, Optional_Contour_Index's discriminant and variant component,
  every drawing primitive and the text metrics.
- Corrections: Connected_Components_With_Stats writes Labels as a direct
  native output (`_labels.create` reuses Int32 C1 storage of Source's size),
  not "always replaced"; Text_Metrics baseline is measured from the
  bottom-most text point up to the baseline; Measure_Text and Draw_Text
  validate Font_Scale before treating empty text as a no-op; shim
  text-geometry limits documented (Font_Scale at most about 15.26).
- Unverified: ellipse rotation direction beyond the 90-degree test;
  retrieval/approximation literal semantics beyond the tested modes.
- Warnings 545 -> 340; coverage 967 -> 1,172 of 1,512 items.

### IMGPROC-DOC-002F — group F histograms, accumulation, integral, EMD

Branch `feature/imgproc-doc-002f-histograms` from DOC-002E head `a465211`.

- 60 declarations documented: image accumulation and running averages,
  integral images, Equalize_Histogram and CLAHE (direct native output), the
  dense and nonuniform histogram types, constructors and accessors, every
  Calculate/Compare/Back_Project/Accumulate overload and Earth Mover's
  Distance (fresh owning results published only after success).
- Corrections: EMD signatures always need equal column counts, including the
  explicit-Cost overloads; Back_Project also rejects
  `abs Scale > Float32_Value'Last`; the Equalize_Histogram example renders as
  a code block. CLAHE documents its actual Region behavior (see findings).
- Unverified: native zero-bin handling in histogram comparison.
- Warnings 340 -> 131; coverage 1,172 -> 1,381 of 1,512 items.

### IMGPROC-DOC-002G — group G Hough and template matching

Branch `feature/imgproc-doc-002g-matching` from DOC-002F head `56e9720`.

- 34 declarations documented: Hough thresholds, line, segment and circle
  records and arrays (with votes), every Find_Hough_* function, generalized
  Hough Ballard and Guil, Template_Matching_Method (score meaning and
  minimum/maximum best match for each of the six methods) and both
  Match_Template overloads (masked: five supported methods, mask rules,
  zero-energy policies).
- Corrections: accepted standard lines and Ballard matches need strictly more
  votes than Hough_Vote_Threshold; unmasked Match_Template writes
  Destination directly (only same-object or same-start aliases are rejected);
  the masked example used a nonexistent Min_Max_Loc procedure and now uses
  `OpenCV.Core.Min_Max_Loc (Scores).Maximum_Location`; the centers-only
  Hough circle search skips the radius limits of Find_Hough_Circles; masked
  normalized squared difference also rejects an all-zero included Template.
- **Phase 2 acceptance reached:** zero GNATdoc warnings and 1,512/1,512
  items documented. `generate_docs.sh` now fails if either baseline records
  any identity (negative test: a baselined missing `@param` fails with
  "documentation baselines must stay empty").
- Warnings 131 -> 0; coverage 1,381 -> 1,512 of 1,512 items.

### IMGPROC-DOC-003 — theme, type links and Ada highlighting

Branch `feature/imgproc-doc-003-presentation` from DOC-002G head `0cd4817`.
Tooling developed in the scratch worktree `dev-003` (local commit
`30978f9`, never pushed) and applied with `git apply -3`.

- Adapted Core tools: `install_gnatdoc_theme.py` (viewport and theme
  metadata, `presentation.json` protection of all non-snippet HTML and the
  native stylesheet) and `highlight_gnatdoc_ada.py` (Core lexer, atomic
  links); Imgproc theme CSS (Core palette without generic-instance styles;
  dashed underline for Core links).
- New Imgproc `link_gnatdoc_types.py`: 331 intra-page type links to
  discovered native anchors and 551 package-level Core links verified
  against Core's `opencv.ads`/`opencv-core.ads` visible parts, opening the
  Core bookmarks `?package=OpenCV` / `?package=OpenCV.Core` at top level;
  69 Standard type marks unlinked; GNATdoc's `…` elision of long
  enumerations handled explicitly.
- Validator: enhancement files allowed, index compared to the themed native
  serialization, external API links limited to the two Core bookmarks,
  independent theme/link/highlight recomputation, representative overload
  link probes.
- Tests: 20 synthetic link/theme/highlight tests and 10 new generated-site
  mutations (127 Python tests in total). Fresh regeneration and repeated
  enhancement are byte-identical.
- Browser (Playwright 1.62 module from `~/.npm/_npx`, Chrome 155): 1280/390
  px, light/dark, landing and API pages, no page overflow, Core links,
  anchor navigation, focus outline, JavaScript-disabled native navigation;
  eight screenshots inspected.

### IMGPROC-DOC-004 — operation-level API browser

Branch `feature/imgproc-doc-004-navigation` from DOC-003 head `910fb21`.

- `docs/api-categories.json`: reviewed manifest of 8 categories covering all
  272 distinct public names (314 declarations) exactly once, derived from the
  functional groups used for DOC-002 and checked against the specification
  at every generation.
- `enhance_gnatdoc_navigation.py`: static categorized declaration list with
  verified native anchors, kinds and overload labels; hidden controls and one
  deferred script added only to the native index; exact rebuild check;
  idempotent. `gnatdoc-navigation.js`: case-insensitive multi-word search,
  live status, Clear, `aria-current` selection, `?op=Name&overload=N`
  bookmarks with Back/Forward/reload, canonicalization of unknown requests.
- Tests: 11 navigation tests (manifest errors, real-site mutations,
  idempotency); 138 Python tests in total, all passing.
- Browser: navigation harness (searches for Gaussian, Warp, Contours, Hough,
  Match_Template, Phase_Correlate and categories; overloads; bookmarks;
  history; keyboard; no-results; JavaScript disabled) and presentation
  harness pass at 1280/390 px in light and dark; screenshots inspected. The
  mobile sidebar keeps Core's 30 % band and scrolls internally.

### IMGPROC-DOC-005 — developer guides and final audit

Branch `feature/imgproc-doc-005-guides` from DOC-004 head `54a6fbe`.

- Five guides in `docs/guides/`: filtering and transforms; color and image
  representation; geometry, features and structural analysis; segmentation,
  contours and morphology; template matching and registration. Topics follow
  the actual API (Imgproc has no separate geometry module: warps live in the
  filtering guide, features and Hough in the analysis guide).
- Five complete example programs in `docs/examples/`, compiled with
  `-gnat2022 -gnata -gnatwa -Werror` and executed with all assertions
  passing; each guide embeds its example verbatim. One draft assertion
  relied on connected-component label order, which the API does not
  guarantee, and was rewritten to search by statistics before publication.
- `render_gnatdoc_guides.py` (Core renderer adapted: `api:Name/N` links to
  verified native anchors, compiled-example rule, pinned markdown-it-py
  3.0.0/mdurl 0.1.2 in `.doc-tools/markdown`), guide stylesheet, landing-page
  Developer Guides section, validator integration (8 HTML pages), 14 guide
  mutation tests, guide browser harness.
- README: documentation pointer; corrected Labels, unmasked Match_Template,
  Warp_Affine/Warp_Perspective Destination statements and the masked method
  list. Landing-page Gaussian_Blur wording corrected the same way.

## Final audit (Phase 6 gate)

Evidence on the DOC-005 worktree (Imgproc stack on `0bcbaa0`, Core
`7bcdc3a`, OpenCV 4.10.0, Linux x86_64):

1. Reproducible pinned generation: Alire 2.1.1, GNAT 16.1.0, GPRbuild
   26.0.1, GNATdoc 26.0.0 gates; fresh regeneration byte-identical.
2. Coverage measured: 1,512/1,512 items (package, 314 declarations including
   every overload, 745 parameters, 114 returns, 256 literals, 82 components
   and discriminants); every comment block attached and rendered.
3. GNATdoc warnings 0 (from 1,357); both baselines empty and required to
   stay empty.
4. Every declaration and overload is navigable: one native section each, a
   categorized browser entry with overload labels, and bookmarks.
5. Internal C ABI units, the private part, the body and Core packages are
   not published (exact file inventory and package checks).
6. Theme, highlighting, type links, navigation and guides pass independent
   recomputation and mutation tests.
7. Real-browser qualification (Playwright 1.62 with Chrome 155): presentation,
   navigation and guide harnesses at 1280/390 px, light/dark, with and
   without JavaScript.
8. Guide examples compile and run; every guide API link resolves to a
   verified anchor.
9. Enhancement steps are idempotent; generation deterministic.
10. Pages publishing remains main-only (pull-request runs: `contents: read`).
11. Production API, ABI, dependencies and behavior unchanged:
    `check_comment_only.py 0bcbaa0` passes; across the whole stack the only
    production file changed is `src/opencv-image_processing.ads` (comments
    and blank lines; one GNATformat realignment). Full AUnit after the
    campaign: 1,129 run, 1,129 passed, 0 failures, 0 errors (identical to
    the Gate 0 baseline).
12. Limitations: see "Findings for the maintainers"; statements that rest on
    OpenCV conventions rather than repository tests are listed per phase;
    GitHub Pages is still disabled, so nothing is deployed yet.

## Findings for the maintainers (not changed: outside documentation scope)

- CLAHE (shim `opencv_imgproc_clahe`): the isolating clone is taken only for
  a same-object or non-continuous Source, so a continuous Region (for
  example full-width rows) is passed as a submatrix and Reflect_101 padding
  can read parent pixels; an agent probe on OpenCV 4.10 differed from a
  clone by up to 14. The clip-limit guard assumes 65536 histogram bins, but
  UInt8 uses 256, so a large finite Clip_Limit can still overflow the
  native int conversion. Documented as implemented.
- README "Connected components" said Labels is always rebound; the shim
  passes it to OpenCV directly, which reuses matching storage (DOC-002E;
  README corrected in DOC-005, as were the "always rebound" claims for the
  unmasked Match_Template and the two warps).
- A default-initialized Histogram_Nonuniform_Dimension (no edges) passed to
  the single-source Calculate_Nonuniform_Histogram appears to raise
  Constraint_Error from `Natural (0) - 1` rather than OpenCV_Error
  (DOC-002F agent reading of the body; untested).
- Guil search defaults (72 angle by 30 scale bins) with the planner limit of
  134217727 accumulator cells reject Scenes above 62137 pixels, so a
  320 x 240 Scene fails with default parameters; README calls the defaults
  "convenient starting values" (DOC-002G, confirmed by compiling the layout
  check).
- README "Template matching" said the masked overload supports three methods
  (it supports five; corrected in DOC-005). `docs/task-052-*.md` is a
  historical task record that predates masked Correlation_Coefficient
  support; it was left unchanged as history.
- Many README feature notes duplicate the specification in prose; only the
  statements proven wrong during this campaign were corrected, and the README
  now states that the specification is authoritative where they differ.
- Native filters that receive a Region as a submatrix may read parent pixels
  during border extrapolation (OpenCV's default without BORDER_ISOLATED); no
  repository test pins this for each filter (DOC-002B).
- Further items are listed in the checkpoints of the phases that found them.

## Remaining roadmap

Each step branches from the previous phase's verified head, rewrites the
baselines it reduces, and opens a stacked review PR; work then continues.

1. **IMGPROC-DOC-002A** — done (see checkpoint).
2. **IMGPROC-DOC-002B** — done (see checkpoint).
3. **IMGPROC-DOC-002C** — done (see checkpoint).
4. **IMGPROC-DOC-002D** — done (see checkpoint).
5. **IMGPROC-DOC-002E** — done (see checkpoint).
6. **IMGPROC-DOC-002F** — done (see checkpoint).
7. **IMGPROC-DOC-002G** — done (see checkpoint): zero warnings, complete
   coverage, empty baselines enforced.
8. **IMGPROC-DOC-003** — done (see checkpoint).
9. **IMGPROC-DOC-004** — done (see checkpoint).
10. **IMGPROC-DOC-005** — done (see checkpoint and final audit).

## Next executable task

The implementation campaign is complete. Remaining actions are external:

1. Independent review of PRs #52 to #61 and the DOC-005 PR in stack order (#52 targets
   `main`; each later PR targets the previous branch). After a PR merges,
   retarget its child PR to `main` with `gh pr edit N --base main` and let
   GitHub recompute the diff; never rewrite published history.
2. A repository administrator enables GitHub Pages (Settings, Pages,
   Source: GitHub Actions, `github-pages` environment limited to `main`)
   before the first merge to `main` that should publish.
3. Inspect hosted CI once per PR head before approving a merge.
4. Decide whether to fix the shim findings below in separate feature work.
