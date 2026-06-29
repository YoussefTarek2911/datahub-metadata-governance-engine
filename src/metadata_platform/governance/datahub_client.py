import logging

logger = logging.getLogger(__name__)


class DataHubClient:
    def __init__(self, gms_url: str, token: str | None = None, dry_run: bool = True):
        self.gms_url = gms_url
        self.token = token
        self.dry_run = dry_run

    def query_datasets(self, platform: str | None = None) -> list[dict]:
        datasets = [
            {
                "urn": "urn:li:dataset:(urn:li:dataPlatform:postgres,customers,DEV)",
                "name": "customers",
                "platform": "postgres",
                "description": "Customer master data",
                "owners": ["urn:li:corpuser:youssef"],
                "fields": ["customer_id", "name", "email"],
            },
            {
                "urn": "urn:li:dataset:(urn:li:dataPlatform:postgres,orders,DEV)",
                "name": "orders",
                "platform": "postgres",
                "description": "Orders transaction table",
                "owners": ["urn:li:corpuser:youssef"],
                "fields": ["order_id", "customer_id", "amount"],
            },
            {
                "urn": "urn:li:dataset:(urn:li:dataPlatform:postgres,payments,DEV)",
                "name": "payments",
                "platform": "postgres",
                "description": None,
                "owners": ["urn:li:corpuser:youssef"],
                "fields": ["payment_id", "order_id"],
            },
            {
                "urn": "urn:li:dataset:(urn:li:dataPlatform:postgres,products,DEV)",
                "name": "products",
                "platform": "postgres",
                "description": "Product catalog",
                "owners": [],
                "fields": ["product_id", "product_name"],
            },
        ]

        if platform:
            return [dataset for dataset in datasets if dataset["platform"] == platform]

        return datasets

    def add_tag(self, entity_urn: str, tag_urn: str) -> None:
        if self.dry_run:
            logger.info("DRY_RUN: would add tag %s to %s", tag_urn, entity_urn)
            return

        logger.info("Would add tag %s to %s", tag_urn, entity_urn)
