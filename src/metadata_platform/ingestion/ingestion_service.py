import logging

from metadata_platform.ingestion.csv_reader import read_csv_metadata
from metadata_platform.ingestion.datahub_emitter import DataHubMetadataEmitter

logger = logging.getLogger(__name__)


class IngestionService:
    def __init__(self, config: dict):
        self.config = config

    def run(self) -> dict:
        source = self.config["source"]
        datahub = self.config["datahub"]
        ingestion = self.config["ingestion"]

        datasets = read_csv_metadata(
            datasets_path=source["datasets_path"],
            schemas_path=source["schemas_path"],
        )

        emitter = DataHubMetadataEmitter(
            gms_url=datahub["gms_url"],
            token=datahub.get("token"),
            dry_run=ingestion.get("dry_run", True),
            env=ingestion.get("env", "DEV"),
        )

        success = 0
        failed = 0

        for dataset in datasets:
            try:
                emitter.emit_dataset(dataset)
                success += 1
            except Exception:
                failed += 1
                logger.exception("Failed to ingest dataset: %s", dataset.name)

        return {
            "total": len(datasets),
            "success": success,
            "failed": failed,
        }
