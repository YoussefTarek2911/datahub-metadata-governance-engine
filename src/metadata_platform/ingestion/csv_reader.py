import csv
from collections import defaultdict

from metadata_platform.ingestion.models import DatasetMetadata, SchemaField


def read_csv_metadata(datasets_path: str, schemas_path: str) -> list[DatasetMetadata]:
    schemas_by_dataset = defaultdict(list)

    with open(schemas_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            schemas_by_dataset[row["dataset_name"]].append(
                SchemaField(
                    name=row["field_name"],
                    type=row["field_type"],
                    description=row.get("field_description"),
                )
            )

    datasets = []

    with open(datasets_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            dataset_name = row["dataset_name"]

            datasets.append(
                DatasetMetadata(
                    platform=row["platform"],
                    name=dataset_name,
                    description=row.get("description") or None,
                    owner=row.get("owner") or None,
                    fields=schemas_by_dataset[dataset_name],
                )
            )

    return datasets
