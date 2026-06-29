import logging

from metadata_platform.ingestion.models import DatasetMetadata
from metadata_platform.utils.urns import dataset_urn

logger = logging.getLogger(__name__)


class DataHubMetadataEmitter:
    def __init__(
        self,
        gms_url: str,
        token: str | None = None,
        dry_run: bool = True,
        env: str = "DEV",
    ):
        self.gms_url = gms_url
        self.token = token
        self.dry_run = dry_run
        self.env = env

    def emit_dataset(self, dataset: DatasetMetadata) -> None:
        urn = dataset_urn(dataset.platform, dataset.name, self.env)

        if self.dry_run:
            logger.info(
                "DRY_RUN: would emit dataset %s with %s fields",
                urn,
                len(dataset.fields),
            )
            return

        logger.info("Would emit dataset to DataHub: %s", urn)
