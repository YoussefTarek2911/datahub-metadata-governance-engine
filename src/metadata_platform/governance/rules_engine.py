import logging

from metadata_platform.governance.conditions import ConditionEvaluator
from metadata_platform.governance.datahub_client import DataHubClient
from metadata_platform.governance.rule_loader import load_rules

logger = logging.getLogger(__name__)


class GovernanceRulesEngine:
    def __init__(self, config: dict, rules_path: str):
        self.config = config
        self.rules = load_rules(rules_path).rules
        self.evaluator = ConditionEvaluator()

        self.client = DataHubClient(
            gms_url=config["datahub"]["gms_url"],
            token=config["datahub"].get("token"),
            dry_run=config["ingestion"].get("dry_run", True),
        )

    def run(self) -> dict:
        total = 0
        failed = 0

        for rule in self.rules:
            datasets = self.client.query_datasets(platform=rule.filter.platform)

            for dataset in datasets:
                total += 1

                try:
                    passed = all(
                        self.evaluator.evaluate(
                            dataset=dataset,
                            property_name=condition.property,
                            expected=condition.expected,
                        )
                        for condition in rule.conditions
                    )

                    actions = rule.on_pass if passed else rule.on_fail

                    for action in actions:
                        if action.action == "add_tag":
                            self.client.add_tag(dataset["urn"], action.tag)
                        else:
                            raise ValueError(f"Unsupported action: {action.action}")

                    logger.info(
                        "Rule '%s' evaluated for dataset '%s': %s",
                        rule.name,
                        dataset["name"],
                        "PASSED" if passed else "FAILED",
                    )

                except Exception:
                    failed += 1
                    logger.exception("Rule evaluation failed")

        return {
            "total_evaluations": total,
            "failed_evaluations": failed,
        }
