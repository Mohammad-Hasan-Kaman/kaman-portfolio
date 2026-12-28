# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.2.0] - 2026-12-28

### Added

- `hreflang` alternates for English, Persian and Arabic on every page, plus an
  `x-default` link pointing at the English version.
- The CV pages (`/en/cv/`, `/fa/cv/`, `/ar/cv/`) are now listed in
  `sitemap.xml`, and every sitemap entry carries its own language alternates.

### Added

- Kamand v6.2.36 and Wave Rider join the project case studies: the live site
  now presents 13 public projects, each linked to its repository. The Kamand
  page links its YouTube video tutorial in all three languages.
- Project and article banners, the red profile avatar and regenerated
  trilingual CV PDFs are committed under `media/`, matching the live site
  file for file.
- Repository housekeeping: issue and pull-request templates under `.github/`,
  refreshed README and this changelog.

### Changed

- Kaman AI Translator content updated to the public v3.6.18 release (twelve
  translation directions across Persian, English, Arabic and French, no
  separate VPN needed); AI Counseling Bot content updated to v1.1.0.
- `seed_data` now seeds the same 13 projects as the live site, with current
  flagship versions, and the content-integrity tests guard that list.
- Trilingual copy, CV data (`cv_data.py`), `llms.txt` / `llms-full.txt` and
  the SEO `updated_at` migration (`0013_seo_updated_at`) synced from the live
  site (17–20 December 2026 updates).

### Changed

- The CV was regenerated from `cv_data.py` with the real release tag of every
  public project, the verified stack (Edge WebView2, CustomTkinter, yt-dlp,
  FastAPI, django-allauth, Jalali calendar, SQLite, nginx/gunicorn) and the
  verified test counts (365 offline checks in the translator, 12 named checks
  in the streaming diagnostics toolkit).
- The testimonial section is now titled "Feedback & Collaborators" in all
  three languages: the two cards are feedback from people the author worked
  with, not client endorsements.

### Fixed

- The de-AI restyle (2026-11-16) is recorded here: a single solid accent,
  solid card surfaces, and the removal of gradients, orbs and emoji icons.
  Follow-up fixes from the heavy test and the 2026-11-17 repository audit:
  home project cards show their localized descriptions, light-theme form
  messages are readable, the empty Desktop filter is gone, the CV
  competency bullets align inside their card, article pages declare their
  `markdown` dependency, and the 404 page shows the site branding again.
- Content facts restored: the translator ships 365 offline tests at
  v3.2.3, Agent Stream Doctor is v0.2.2, and the AI Counseling Widget
  is v2.0.0.

### Removed

- Unverifiable claims from the CV: "Bootstrap" and the IDE list
  ("VS Code, PyCharm, Visual Studio").

## [1.1.0] - 2026-10-25

### Added

- Markdown rendering for note bodies (headings, lists, code blocks, tables)
  with matching note-detail CSS.
- Note cover images, trilingual CV PDFs and the profile avatar committed
  under `media/`.

### Changed

- The Articles section is renamed to Notes in all three languages.
- Mobile fixes: one-column note cards, visible note detail pages and a
  typography pass.

## [1.0.0] - 2026-09-22

### Added

- First public release of the trilingual Django portfolio running live at
  [mhkaman.com](https://mhkaman.com).
- Three languages — English, Persian and Arabic — with automatic RTL layout and
  language-prefixed URLs (`/en/`, `/fa/`, `/ar/`).
- Fully dynamic content: profile, projects, skills, services, testimonials,
  articles and UI texts are all editable from the admin.
- An educational blog and an admin analytics view.
