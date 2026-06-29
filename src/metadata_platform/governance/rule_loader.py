import yaml

from metadata_platform.governance.rule_models import GovernanceRulesFile


def load_rules(path: str) -> GovernanceRulesFile:
    with open(path, "r", encoding="utf-8") as f:
        raw = yaml.safe_load(f)

    return GovernanceRulesFile.model_validate(raw)
