from metadata_platform.governance.conditions import ConditionEvaluator


def test_has_owner_true():
    dataset = {"owners": ["urn:li:corpuser:youssef"]}
    evaluator = ConditionEvaluator()

    assert evaluator.evaluate(dataset, "hasOwner", True) is True


def test_has_owner_false():
    dataset = {"owners": []}
    evaluator = ConditionEvaluator()

    assert evaluator.evaluate(dataset, "hasOwner", True) is False


def test_has_description_true():
    dataset = {"description": "Customer table"}
    evaluator = ConditionEvaluator()

    assert evaluator.evaluate(dataset, "hasDescription", True) is True


def test_min_field_count():
    dataset = {"fields": ["id", "name"]}
    evaluator = ConditionEvaluator()

    assert evaluator.evaluate(dataset, "minFieldCount", 2) is True
