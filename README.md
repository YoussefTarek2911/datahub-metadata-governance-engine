# DataHub Metadata Governance Engine

## Overview

This project is a metadata ingestion and governance rules engine built for DataHub.

It has two main parts:

1. Metadata ingestion pipeline
2. Governance rules engine

The ingestion pipeline reads metadata from CSV files and converts it into dataset metadata objects. The governance engine reads YAML rules, evaluates datasets, and applies governance tags in dry-run mode.

## Tech Stack

- Python 3.12
- DataHub / acryl-datahub
- Pydantic
- PyYAML
- Typer
- Pytest
- Docker
- Docker Compose

## Project Structure

datahub-metadata-governance-engine/
- configs/
  - sources.yml
  - governance_rules.yml
- data/
  - datasets.csv
  - schemas.csv
- src/metadata_platform/
  - cli.py
  - ingestion/
  - governance/
  - utils/
- tests/
- Dockerfile
- docker-compose.yml
- requirements.txt
- README.md

## How to Run Locally

Create virtual environment:

python -m venv .venv

Activate it on Windows:

.venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

Set Python path:

$env:PYTHONPATH="src"

Run ingestion:

python -m metadata_platform.cli ingest

Run governance:

python -m metadata_platform.cli govern

## How to Run Tests

$env:PYTHONPATH="src"
pytest -v

Expected result:

6 passed

## How to Run with Docker

Build image:

docker build -t metadata-engine:latest .

Run ingestion:

docker run --rm metadata-engine:latest python -m metadata_platform.cli ingest

Run governance:

docker run --rm metadata-engine:latest python -m metadata_platform.cli govern

Run with Docker Compose:

docker compose up --build

## Metadata Source

The project currently uses CSV files as the metadata source.

data/datasets.csv contains dataset-level metadata:

- platform
- dataset_name
- description
- owner

data/schemas.csv contains schema-level metadata:

- dataset_name
- field_name
- field_type
- field_description

CSV was selected because it is simple, testable, and easy to replace later with PostgreSQL, APIs, or data warehouse catalogs.

## Ingestion Pipeline

The ingestion pipeline:

1. Reads configs/sources.yml
2. Reads data/datasets.csv
3. Reads data/schemas.csv
4. Joins datasets with schema fields
5. Generates deterministic DataHub URNs
6. Emits metadata in dry-run mode
7. Returns total, success, and failed counts

## Governance Rules Engine

The governance engine:

1. Reads configs/governance_rules.yml
2. Loads governance rules
3. Queries datasets using a DataHub client abstraction
4. Evaluates conditions
5. Applies pass/fail actions
6. Logs tag actions in dry-run mode

Supported conditions:

- hasOwner
- hasDescription
- minFieldCount

Supported action:

- add_tag

## Dry Run Mode

Dry-run mode is enabled in configs/sources.yml.

When dry-run is enabled, the project does not write to DataHub. It only logs what would happen.

## Idempotency

The project uses deterministic DataHub URNs.

Example:

urn:li:dataset:(urn:li:dataPlatform:postgres,customers,DEV)

The same platform, dataset name, and environment always produce the same URN. This prevents duplicate metadata entities and makes repeated ingestion safe.

## Error Handling

Each dataset is processed independently.

If one dataset fails, the pipeline logs the error and continues processing the remaining datasets.

The final result includes:

- total records
- successful records
- failed records

## Schema Evolution

Schema evolution is handled by emitting the latest schema for the same deterministic dataset URN.

If a column is added, removed, or changed, the next ingestion run updates metadata for the same dataset.

In a production version, I would add:

- schema diff detection
- schema version history
- breaking-change alerts
- approval workflow for incompatible changes

## Scaling to 10,000 Datasets

For 10,000 datasets, I would improve the design with:

- batch processing
- pagination
- retries with exponential backoff
- rate limiting
- checkpointing
- parallel workers with bounded concurrency
- metrics and monitoring

## Adding New Rule Types

The rules engine uses a condition evaluator.

To add a new rule type, add a new condition handler and register it in the handlers dictionary.

The core rules engine does not need to change.

## Testing Without Live DataHub

The governance engine is tested using a fake DataHub client.

This allows testing rule evaluation, pass/fail logic, and tag actions without requiring a live DataHub instance.

## Current Status

Completed:

- Local ingestion dry-run
- Local governance dry-run
- Unit tests
- Docker build
- Docker ingestion run
- Docker governance run
- Docker Compose run

## Limitations

The current version uses a fake DataHub client for governance and dry-run logging for ingestion.

A production version would connect to a live DataHub instance using the DataHub SDK or GraphQL API.

## Kubernetes Bonus

The project includes Kubernetes manifests under the k8s folder.

Files:

- k8s/configmap.yaml
- k8s/ingestion-cronjob.yaml
- k8s/governance-cronjob.yaml

Apply manifests:

kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/ingestion-cronjob.yaml
kubectl apply -f k8s/governance-cronjob.yaml

The ingestion CronJob runs every 6 hours.
The governance CronJob runs every 6 hours, 30 minutes after ingestion.
