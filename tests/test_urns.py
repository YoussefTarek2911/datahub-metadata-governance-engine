from metadata_platform.utils.urns import dataset_urn


def test_dataset_urn_is_deterministic():
    urn1 = dataset_urn("postgres", "customers", "DEV")
    urn2 = dataset_urn("postgres", "customers", "DEV")

    assert urn1 == urn2


def test_dataset_urn_changes_with_env():
    dev_urn = dataset_urn("postgres", "customers", "DEV")
    prod_urn = dataset_urn("postgres", "customers", "PROD")

    assert dev_urn != prod_urn
