# QA — RealArchitect 0.3.4-rc.2 (pre-release candidate)

- RC1 reproduction on CPython 3.10.22: 30/31 passed. Actual contrast ratio 17.165480752434394 vs fixture 17.16548075243439; difference ~3.6e−15. The 4.5 minimum and PASS status never changed. No CLI behavior change.
- RC2 keeps exact structural metadata comparison and numerical ratio tolerance to 8 decimal places. Local tree: 31/31 PASS on CPython 3.10.22 and 3.12.16; extracted code/docs package also passed 31/31 under both versions. Host activation and production accessibility are not certified.

# QA — RealArchitect 0.3.4-rc.1 (pre-release)

- New second synthetic teaching brief: exact EN/FA HTML regeneration, localized pending status, static RTL check and seven identical swatches. One opaque text/surface contrast pair: 17.16548:1, required 4.5:1.
- Offline regression suite contains 31 tests. No change to CLI behavior, no host activation or production accessibility certification.
- Prior v0.3.3 QA below is historical.

# QA — RealArchitect 0.3.3 (pre-release candidate)

This candidate incorporates the released v0.3.2 and v0.3.1 fixes while retaining current main documentation and website. The v0.3.2 public tag and package are unchanged.

- Local Linux Python offline suite: 29 tests passed, including original v0.3.0 checks, restored Persian/English state and swatch tests, rendered contrast near the WCAG threshold, RTL keyword case and symlink handling.
- CLI: token, contrast, SVG structure, skill frontmatter/layout and Brand DNA checks passed on included examples.
- Reproduced old raw-color result 4.5036:1 versus generated CSS #777777 on white at 4.4781:1. The updated checker correctly reports FAIL at minimum 4.5.
- Tests are limited to the supported token set, pattern-based RTL linting and offline CLI behavior. Host activation, live browser/Windows UI, GitHub Actions, trademark clearance and production accessibility have not been verified.

## Historical public beta notes

### QA — RealArchitect Beta 1 (`v0.1.0-beta.1`)

Public release naming refresh from unpublished internal Beta.3; retains Graphite Nexus 1.1. Local unit tests rerun: PASS (see unit-test-log.txt). All SVG sources parsed as XML, all branded PNG assets decoded, and old central diamond path absent from SVGs. Approved raster cutout and separately reconstructed vector master retained.

Historical beta.2 contrast and browser smoke results are not a new browser test. No cross-agent testing, fresh browser navigation/persistence, GitHub Actions, trademark clearance or public release performed in this revision. Fieldnote remains an independent example brand and its screenshot is unchanged.
