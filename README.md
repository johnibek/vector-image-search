# img-search-mock

A minimal vector image search project built with Python and [Weaviate](https://weaviate.io/) for learning purposes.

> **Note:** This project is intended strictly for learning and local experimentation. It is **not** ready for production use.

## Overview

The project demonstrates image-to-image similarity search using Weaviate's `img2vec-neural` module (`resnet50` via PyTorch):

1. Images in `images-to-index/` are base64-encoded and inserted into a Weaviate collection (`Images`).
2. Weaviate sends each image to the `i2v-neural` inference container to generate vector embeddings.
3. A query image (`image-to-query.jpg`) is encoded and searched against the collection using `near_image` to find the top 3 most similar images by vector distance and certainty.

## Project Structure

- `docker-compose.yml` — Runs local Weaviate (`1.40.3`) and `img2vec-pytorch:resnet50` (`i2v-neural`) containers.
- `weaviate_client.py` — `WeaviateImgToVecClient` wrapper for connecting to local Weaviate, creating the `Images` collection, encoding images, and indexing them.
- `indexer.py` — Entrypoint script that indexes all images in `images-to-index/`.
- `main.py` — Entrypoint script that queries Weaviate with `image-to-query.jpg` and prints the top 3 matches.
- `images-to-index/` — Sample dataset of cat, dog, and monkey images.
- `image-to-query.jpg` — Sample image used for similarity search.
- `pyproject.toml` / `uv.lock` — Python project configuration and dependency lockfile.

## Prerequisites

- [Docker](https://www.docker.com/) and Docker Compose
- Python `>= 3.13`
- [`uv`](https://docs.astral.sh/uv/) (recommended) or `pip`

## Getting Started

### 1. Start Weaviate and the image vectorizer

```bash
docker compose up -d
```

This starts Weaviate on ports `8080` (HTTP) and `50051` (gRPC) along with the `i2v-neural` ResNet-50 service (configured for CPU inference).

### 2. Install Python dependencies

Using `uv`:

```bash
uv sync
```

### 3. Index the sample images

```bash
uv run python indexer.py
```

This creates the `Images` collection (if it does not already exist) and inserts every file from `images-to-index/`.

### 4. Run a similarity search

```bash
uv run python main.py
```

Example output:

```text
Most similar images:
    -  dog1.jpg (distance: 0.12) (certainty: 0.94)
    -  dog2.jpg (distance: 0.18) (certainty: 0.91)
    -  dog3.jpeg (distance: 0.25) (certainty: 0.88)
```

### 5. Stop the containers

```bash
docker compose down
```

## Why This Is Not Production-Ready

- **Authentication disabled:** Weaviate is configured with `AUTHENTICATION_ANONYMOUS_ACCESS_ENABLED: 'true'`.
- **Ephemeral storage:** No host volume is mounted in `docker-compose.yml`, so indexed data is lost when containers are removed.
- **CPU-only inference:** `ENABLE_CUDA` is set to `'0'`.
- **No deduplication or validation:** Re-running `indexer.py` inserts duplicate objects, and `images-to-index/` is read without filtering non-image files.
- **Hardcoded local paths:** `image-to-query.jpg` and `images-to-index/` are hardcoded for local testing.
