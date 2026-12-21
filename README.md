<div align="center">

# Adaptive Thinking Protocol

**Reason adaptively. Retrieve evidence. Execute experiments. Verify results.**

[![Protocol](https://img.shields.io/badge/protocol-v6.3-blue)](model_instructions/v6.3.txt)
[![Extended](https://img.shields.io/badge/extended-v6.2-lightgrey)](model_instructions/v6.2.txt)
[![Validation](https://img.shields.io/badge/validation-local%20checks-blue)](scripts/validate.py)

[中文说明](README.zh-CN.md) · [Changelog](CHANGELOG.md) · [Roadmap](docs/roadmap.md) · [Evaluation](evals/README.md)

</div>

## Overview

Adaptive Thinking Protocol (ATP) is a model-agnostic instruction framework for evidence-driven AI work. It complements native reasoning with adaptive effort, iterative retrieval, empirical tests, correction, and verifiable execution summaries.

ATP is an instruction protocol, not a reasoning model or an agent runtime. It does not unlock hidden reasoning, grant tools, or guarantee accuracy.

## Architecture

```mermaid
flowchart TD
 A[Task and constraints] --> B[Adaptive effort]
 B --> C[Evidence or experiment]
 C --> D[Inspect actual results]
 D --> E{Acceptance criteria met?}
 E -->|No: revise| C
 E -->|Yes| F[Answer and limitations]
```

## Quick start

1. Select [V6.3 compact](model_instructions/v6.3.txt) or [V6.2 extended](model_instructions/v6.2.txt).
2. Add the instructions to a supported custom instruction field or task prompt.
3. Ask a normal question. Tool availability and platform limits still apply.
4. Assess actual outcomes using the [evaluation plan](evals/README.md).

## Version selection

| Version | Focus | Provenance | File |
|---|---|---|---|
| V1 | Adaptive reasoning | reconstructed | [Text](model_instructions/reconstructed/v1.txt) |
| V2 | Competing hypotheses and correction | reconstructed | [Text](model_instructions/reconstructed/v2.txt) |
| V3 | Observable summaries | reconstructed | [Text](model_instructions/reconstructed/v3.txt) |
| V4 | Iterative search | reconstructed | [Text](model_instructions/reconstructed/v4.txt) |
| V5 | Interleaved execution | reconstructed | [Text](model_instructions/reconstructed/v5.txt) |
| V5.1 | Compact interleaved protocol | reconstructed | [Text](model_instructions/reconstructed/v5.1.txt) |
| V5.2 | Sandbox and search synergy | reconstructed | [Text](model_instructions/reconstructed/v5.2.txt) |
| V6 | Unified empirical protocol | reconstructed | [Text](model_instructions/reconstructed/v6.txt) |
| V6.1 | Compact unified protocol | reconstructed | [Text](model_instructions/reconstructed/v6.1.txt) |
| V6.2 | Empirical protocol | original-file | [Text](model_instructions/v6.2.txt) |
| V6.3 | Empirical protocol | original-file | [Text](model_instructions/v6.3.txt) |

V6.3 is 4,497 Unicode characters with LF line endings (4,547 with original CRLF). Normalize line endings for a strict 4,500-character field. Original archives are not silently edited.

Historical reconstructions are illustrative, not original releases. See [version history](docs/version-history.md).

## Design principles

- Scale effort to task complexity and uncertainty.
- Retrieve primary evidence and counterevidence when needed.
- Execute tests only with available, authorized tools.
- Distinguish observations, assumptions, and inferences.
- Report actual actions and concise evidence summaries, not private deliberation.
- Never fabricate execution or citations.

## Repository structure

```text
model_instructions/   Original files and labeled reconstructions
manifest.json         Provenance, length and hashes
docs/                 Architecture and roadmap
evals/                Evaluation design and cases
scripts/              Archive validation
.github/workflows/    Continuous integration
```

## Development

Run `python3 scripts/validate.py` from the repository root. This checks archive integrity, not model behavior. No benchmark superiority is claimed; behavioral evaluation is pending.

## Acknowledgments

Inspired by the versioned instruction architecture of [Thinking-Claude](https://github.com/richards199999/Thinking-Claude). ATP focuses on observable task execution rather than internal monologue.

## License

A project license has not yet been selected by the maintainer. No third-party prompt text has been copied into this repository.
