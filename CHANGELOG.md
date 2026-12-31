# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## Unreleased

### Added
- Initial version
- Add CI gate job to generated CI workflows, providing a single required status check
- Add GitHub Release with the package distributions and SLSA provenance to the generated publish workflow, for the Scorecard Signed-Releases check
- Document packaging, release flow, and provenance verification in generated AGENTS.md
- Add Hypothesis property-based tests and an Atheris fuzz target to generated projects, for the Scorecard Fuzzing check
- Add OpenSSF Scorecard badge to generated README badges, and reorder badges consistently with generator-node
- Document workflow conventions, repository governance, and supply chain security in generated AGENTS.md

### Changed
- Limit gh-pages publishing in generated CI workflows to the first matrix item, avoiding concurrent gh-pages pushes
- Publish generated packages to PyPI with pypa/gh-action-pypi-publish using trusted publishing, instead of make publish with a stored API token, making the publish workflow detectable by the Scorecard Packaging check
- Upgrade release-action to v2.3.0 in generated release workflows, releasing on a release branch with a pull request instead of pushing to the default branch
- Upgrade save-changes-action to v2.1.0 in generated upgrade-deps workflows, committing dependency upgrades to a branch with a pull request instead of pushing to the default branch
