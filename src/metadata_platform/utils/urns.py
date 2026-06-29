def dataset_urn(platform: str, dataset_name: str, env: str = "DEV") -> str:
    return f"urn:li:dataset:(urn:li:dataPlatform:{platform},{dataset_name},{env})"


def platform_urn(platform: str) -> str:
    return f"urn:li:dataPlatform:{platform}"
