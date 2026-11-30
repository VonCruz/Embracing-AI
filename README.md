# Embracing AI — Explainable Collaboration Matching

A runnable research prototype for discovering potential collaborators using shared goals, interests and skills. This is an independent demonstration, not a release of proprietary technology.

## Quick start

Requires Python 3.10+; no third-party packages, API keys or accounts.

```sh
python -m embracing.server
```

Open http://127.0.0.1:8000 and choose a synthetic profile.

```sh
python -m unittest discover -s tests -v
curl 'http://127.0.0.1:8000/api/matches?id=p1'
```

## Architecture

```mermaid
flowchart TD
  UI[Browser interface] --> API[Local REST API]
  API --> Engine[Matching engine]
  API --> Data[Synthetic JSON profiles]
  Engine --> Result[Ranked scores and explanations]
  Result --> UI
```

The baseline computes Jaccard similarity (intersection divided by union) separately for normalized goals, interests and skills. Empty sets score zero. The weighted score is 0.5 × goals + 0.3 × interests + 0.2 × skills. Results exclude the selected profile and break score ties by ID.

## Example

Alex and Sam share both goals and interests and one of three distinct skills, yielding 0.8667. Jordan shares fewer attributes and Casey shares none. See `examples/profiles.json` and `examples/matches.json` for reproducible inputs and outputs.

| Endpoint | Purpose |
|---|---|
| `GET /` | Interactive demo |
| `GET /api/profiles` | Synthetic profiles |
| `GET /api/matches?id=p1` | Ranked recommendations |
| `GET /health` | Health check |

Unknown profile IDs return HTTP 404. The service binds to localhost by default.

## Repository structure

- `embracing/engine.py`: deterministic ranking and explanations
- `embracing/server.py`: local HTTP API
- `embracing/index.html`: responsive browser interface
- `examples/`: synthetic input and reference output
- `tests/`: unit and HTTP integration tests
- `.github/workflows/ci.yml`: automated tests across Python versions
- `docs/`: design notes and roadmap

## Limitations and responsible use

This is a heuristic recommender, not a trained model or validated predictor of interpersonal compatibility. Weights are illustrative, not empirically calibrated. Scores are similarity values, not probabilities. Only synthetic profiles are included. Do not use this prototype to make employment, admissions or other high-stakes decisions. The local HTTP server lacks authentication, persistence and production hardening.

Future work: consent-based profile management, semantic embeddings, evaluation against opt-in feedback, bias and privacy testing, and production-grade authentication and deployment. These are proposals, not implemented capabilities.
