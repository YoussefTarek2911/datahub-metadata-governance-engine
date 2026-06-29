class ConditionEvaluator:
    def evaluate(self, dataset: dict, property_name: str, expected):
        handlers = {
            "hasOwner": self._has_owner,
            "hasDescription": self._has_description,
            "minFieldCount": self._min_field_count,
        }

        if property_name not in handlers:
            raise ValueError(f"Unsupported condition type: {property_name}")

        return handlers[property_name](dataset, expected)

    def _has_owner(self, dataset: dict, expected: bool) -> bool:
        result = bool(dataset.get("owners"))
        return result == expected

    def _has_description(self, dataset: dict, expected: bool) -> bool:
        result = bool(dataset.get("description"))
        return result == expected

    def _min_field_count(self, dataset: dict, expected: int) -> bool:
        return len(dataset.get("fields", [])) >= expected
