import logging
import yaml
import typer

from metadata_platform.ingestion.ingestion_service import IngestionService
from metadata_platform.governance.rules_engine import GovernanceRulesEngine

app = typer.Typer()

logging.basicConfig(level=logging.INFO)


def load_config(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


@app.command()
def ingest(config: str = "configs/sources.yml"):
    cfg = load_config(config)
    result = IngestionService(cfg).run()
    typer.echo(result)


@app.command()
def govern(
    config: str = "configs/sources.yml",
    rules: str = "configs/governance_rules.yml",
):
    cfg = load_config(config)
    result = GovernanceRulesEngine(cfg, rules).run()
    typer.echo(result)


if __name__ == "__main__":
    app()
