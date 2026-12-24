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
