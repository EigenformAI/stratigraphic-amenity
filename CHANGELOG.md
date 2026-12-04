# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.1] - 2026-12-04

### Fixed

* The MCP Registry launch command now passes `--python 3.11` to `uvx`. Without it `uvx`
  chose the newest installed Python, where the pinned `numpy` and `pillow` have no wheels,
  so registry installs failed on machines without a C compiler.

### Changed

* Installation docs now describe the published PyPI package and the `uvx` launch.

## [0.1.0] - 2026-12-04

### Added

* Initial public Stratigraphic Amenity Python SDK and local stdio MCP server.
* Geologic-map registration, processing boundaries, affine georeferencing,
  knowledge-provider queries, legend enrichment, and evidence overlays.
* Opaque `geomap://` resources and capability discovery for agent workflows.
* Explicit optional installation profiles for MCP, georeferencing, local and
  network knowledge, Earth Engine, semantic retrieval, and detector clients.
* Public provenance, security, contribution, support, citation, CI, and trusted
  release infrastructure.
* Attributed installer for the pinned PEACE YOLOv10 runtime, published detector weights, K2
  material, USGS earthquake history, and GEM active-fault data.
* `stratigraphic-amenity` console script, an alias of `stratigraphic-amenity-mcp`, so
  `uvx --with "stratigraphic-amenity[mcp,geo]" stratigraphic-amenity` starts the MCP server.
* Listing in the official MCP Registry as `io.github.EigenformAI/stratigraphic-amenity`,
  published from `server.json` by the release workflow after the PyPI release.

### Security

* Kept live network access opt-in and constrained local map access to configured
  roots.
* Kept optional PEACE assets out of Python distributions while enforcing source attribution,
  selected-subtree extraction, archive traversal checks, and detector-weight SHA-256 validation.

[Unreleased]: https://github.com/EigenformAI/stratigraphic-amenity/compare/v0.1.1...HEAD
[0.1.1]: https://github.com/EigenformAI/stratigraphic-amenity/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/EigenformAI/stratigraphic-amenity/releases/tag/v0.1.0
