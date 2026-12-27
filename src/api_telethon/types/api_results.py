from __future__ import annotations
from typing import Any, Generic, TypedDict, TypeVar

from .dict_ping import DictPing


T = TypeVar("T")


class Result(TypedDict, Generic[T]):
    version: str
    result: T

# ResultBool = Result[bool]
ResultInt = Result[int]
ResultStr = Result[str]
ResultDict = Result[dict[str, Any]]
ResultListStr = Result[list[str]]
ResultDictPing = Result[DictPing]