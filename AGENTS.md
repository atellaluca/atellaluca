# Portfolio engineering guidelines

## Project overview

Luca Atella's public professional technical portfolio uses MkDocs Material,
Poetry-managed dependencies, and English/Italian localization. GitHub Actions
builds and validates the site before publishing to GitHub Pages at
`https://profile.atellaluca.com/`. Custom SEO hooks and validation scripts are
part of the architecture, not optional build extras.

## Professional positioning

Keep a coherent identity centered on **Software Architecture and Systems
Engineering**. Represent Backend Engineering, Platform Engineering, System
Integration, Cloud and Infrastructure Engineering, Developer Tooling, Software
Supply Chain, Embedded Systems, Hardware and Software Diagnostics, Technical
Leadership, Operational Reliability, and Business Continuity where supported.

- Support every professional claim with existing evidence or explicit owner
  confirmation. A desired positioning is not evidence of experience.
- Distinguish production systems, professional interventions, open-source
  projects, research and experimentation, prototypes, reference architectures,
  and personal technical projects.
- Never invent achievements, employment history, clients, metrics,
  certifications, adoption figures, responsibilities, or production deployments.
- Distinguish personal contributions from team achievements and architectural
  goals from implemented, verified behavior.

## Confidentiality and publication boundaries

This repository is intended for public publication. Keep unreleased proprietary
products, confidential business initiatives, and private professional
presentations outside it. Do not introduce their names, identifying
implementation details, private screenshots or documentation, commercial
strategies, customer information, or unpublished roadmaps.

Apply these boundaries to Markdown, source code, comments, reports, metadata,
assets, configuration, Git commit messages, and generated content. Generic
competencies acquired through private work may be documented only with explicit
owner confirmation and without confidential information. Do not create a public
Products section for unreleased work. Existing public material does not authorize
additional disclosure.

## Content guidelines

- Preserve technical accuracy and professional credibility. Prefer concrete
  engineering decisions, constraints, trade-offs, and demonstrated outcomes;
  avoid exaggerated marketing language and unsupported generic claims.
- Maintain consistency across the homepage, case studies, technical profile,
  services, and CV. Do not present experimentation as production work or expose
  confidential client information.
- Preserve historical context for older presentations. For ImportSpy,
  distinguish historical runtime-contract validation from the current
  policy-as-code admission pipeline before explicit execution. Date and verify
  version-specific claims against official sources; do not describe proposals
  as implemented integrations or infer production adoption.
- Treat `reports/seo/` as historical evidence, not proof of the current build.

## Localization

- English is the default at `/`; Italian is served under `/it/`.
- Preserve `mkdocs-static-i18n` suffix localization: `page.md` and `page.it.md`.
  Maintain equivalent information, qualifications, and scope in both languages,
  using natural professional wording and translated interface elements.
- Preserve public URLs, working redirects, and direct cross-language navigation.
  Never redirect visitors according to browser language preferences.
- Services are a deliberate exception to matching slugs: `docs/services.md`
  serves `/services/`; `docs/servizi.it.md` serves `/it/servizi/`, the business-card
  QR destination. `services.it.md` and `servizi.md` are redirect stubs. Preserve
  their hook-managed navigation, alternates, and aliases.

## Architecture and implementation

| Location | Responsibility |
| --- | --- |
| `README.md`, `mkdocs.yml` | Project context, navigation, Material theme, i18n, extensions, hooks, and CSS. |
| `pyproject.toml`, `poetry.lock` | Poetry configuration and locked dependencies; Python >=3.13, CI on 3.13. |
| `docs/` | Bilingual content, eight case-study directories, assets, CV sources, `CNAME`, robots, and image sitemap. |
| `docs/stylesheets/` | Portfolio and services layouts, responsive styling, CV and print rules. |
| `overrides/main.html`, `overrides/404.html` | Titles, social metadata, JSON-LD, and the custom error page. |
| `hooks/seo.py` | Services localization, search exclusions, canonical handling, sitemap/gzip, hreflang, and legacy redirects. |
| `scripts/` | SEO, static-site and browser checks, plus CV PDF export scripts. |
| `.github/workflows/deploy.yml` | Locked dependency installation, strict build, SEO validation, then publication of the validated site. |
| `reports/seo/` | Previous audits and indexing-recovery reports. |
| `site/` | Ignored, generated build output; never edit it manually. |

- Preserve MkDocs, Poetry, custom SEO hooks, canonical URLs, sitemap and hreflang
  behavior, legacy redirects, language switching, CV export, responsive behavior,
  accessibility features, and automated validation.
- Hreflang belongs in the sitemap, with reciprocal absolute EN/IT links and an
  English `x-default`. The hook removes HTML-head alternates to avoid Material
  9.7 navigation interception and page-level sitemap probes; do not undo this.
- Preserve noindex/search/sitemap exclusions for print pages and redirects,
  print-page canonicals to localized CV pages, and immediate HTML refreshes for
  legacy URLs on GitHub Pages. Keep robots and image sitemap consistent.
- Avoid unrelated refactoring. New frameworks or dependencies require a clear
  technical justification. Do not update the lockfile during baseline work.

## Validation and CV workflow

Reuse a working Poetry environment when available. Install locked dependencies
only when required, without changing `poetry.lock`:

```sh
poetry install --no-interaction --no-root
poetry run mkdocs build --strict
poetry run python scripts/check_seo.py site
poetry run python scripts/check_site.py site
```

Run the existing browser check for relevant interface changes and baseline audits
when its environment is available:

```sh
# Only if the Playwright Chromium binary is missing:
poetry run playwright install chromium
poetry run python scripts/check_browser.py site
```

The SEO check covers canonical/localization signals, metadata, structured data,
search exclusions, sitemaps, and redirects. The static check also covers
non-indexed HTML, local resources and fragments, duplicate IDs, and image alt
attributes. Browser checks cover Chromium rendering, diagrams, service-page
viewports, mobile navigation, language switching, search, contact links, and
basic article accessibility. They intercept the production origin to serve the
local build; fonts and Mermaid's CDN still need network access. Optional review
screenshots: `--screenshots /tmp/portfolio-qa`.

CI currently enforces the strict build and SEO check only; do not assume the
static-site or browser checks ran in CI. These checks do not establish full
accessibility compliance, translation equivalence, or professional claim accuracy.
Report actual commands and outcomes; never claim an unexecuted check passed.
Separate pre-existing failures, new regressions, and environment limitations.

For authorized CV changes:

1. Keep `docs/cv.md`, `docs/cv.it.md`, and the separately maintained English print
   source `docs/cv-pdf.md` consistent. Both languages currently link the same
   English PDF; there is no separate Italian print source.
2. With Playwright and Chromium available, run:
   `poetry run python scripts/export_cv_pdf.py`.
   It builds `site/cv-pdf/index.html`, prints A4 through Chromium, writes
   `docs/assets/Luca-Atella-CV.pdf`, and copies it to the linked path
   `docs/assets/cv/Luca-Atella-CV.pdf`.
3. Inspect the PDF content and pagination and verify both copies match. Rebuild
   with `poetry run mkdocs build --strict` afterward: the export builds before
   writing the PDFs, so its initial site output contains the previous assets.
   Run the SEO/static checks and the browser check when relevant.
4. `scripts/export.py` is an alternative script that writes
   `docs/assets/Luca-Atella-CVoggi.pdf`; it does not refresh the linked PDF. Use
   `export_cv_pdf.py` for the published CV. Do not regenerate CV assets during a
   governance-only or read-only audit session.

## Git workflow

At the start of a macrosession, read these instructions, relevant repository
files, and recent history. Inspect:

```sh
git status --short --branch
git branch --show-current
git log -20 --oneline
git diff
git diff --cached
```

For this modernization, if starting on `main`, create and switch to
`feat/portfolio-professional-evolution`; inspect and reuse it if it already
exists and is appropriate. If already on another development branch, report it
and understand the existing work before changing branches.

- Preserve user changes. Never discard, overwrite, reset, stash, or incorporate
  unrelated changes into the macrosession commit.
- Every completed implementation macrosession produces **exactly one coherent
  commit**. On resumption, check whether it already exists; never duplicate it
  or create an empty commit. Do not begin the next macrosession autonomously.
- Use Conventional Commits: `<type>(<scope>): <description>`.
  Allowed types: `feat`, `fix`, `docs`, `refactor`, `style`, `test`, `chore`,
  `perf`, `ci`, `build`.
- Write English commit messages with an imperative, lowercase subject
  description, no trailing period, and preferably at most 72 subject characters.
  Include a meaningful explanatory body and accurate validation summary.
- Stage only task files, explicitly by path, and review the complete staged diff.
  Never bypass Git hooks. Never push or merge automatically, amend a previous
  commit without authorization, or rewrite history without authorization.
- Resolve regressions introduced by the session before committing. If completion
  is blocked, preserve the work and explain the blocker without a misleading
  completion commit.

Before committing:

```sh
git diff --check
git diff --cached --check
git diff --cached --stat
git diff --cached
```

After committing, report:

```sh
git log -1 --oneline
git status --short --branch
```

## Session completion report

Conclude each macrosession with: objective completed; files changed; main
implementation decisions; validation commands and actual outcomes; remaining
limitations; commit hash and subject; current branch and working-tree status.
Distinguish preserved user changes from session changes. For an interrupted
session, also identify recovered work, completed work, and anything pending.

## Macrosession 01 scope

This initialization session is limited to repository governance, read-only
inspection/audit, and baseline validation. The only intended tracked change is
root `AGENTS.md`. Do not redesign the website, modify public content, fix
unrelated pre-existing issues, or create additional audit files. Return audit
findings directly in Italian, including structure, positioning, localization,
ImportSpy, HumaxGuardian visibility, chronology, CV workflow, SEO, responsive
design, accessibility, validation coverage, technical debt, and modernization
priorities. Compare ImportSpy with official documentation, GitHub, and PyPI when
external access is available.

Use the single commit subject:
`chore(repo): define portfolio engineering guidelines`.
Explain governance, bilingual requirements, confidentiality, validation, and
commit conventions in its body, including actual validation results. Do not
push, merge, deploy, create a pull request, or start macrosession 02. Wait for the
next explicit implementation request.
