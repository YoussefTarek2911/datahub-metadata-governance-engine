from typing import Any, List, Optional
from pydantic import BaseModel


class RuleCondition(BaseModel):
    property: str
    expected: Any


class RuleAction(BaseModel):
    action: str
    tag: Optional[str] = None


class RuleFilter(BaseModel):
    platform: Optional[str] = None


class GovernanceRule(BaseModel):
    name: str
    filter: RuleFilter
    conditions: List[RuleCondition]
    on_pass: List[RuleAction]
    on_fail: List[RuleAction]


class GovernanceRulesFile(BaseModel):
    rules: List[GovernanceRule]
