from __future__ import annotations
from typing import TypedDict


class DictPing(TypedDict):
    title: str
    description: str
    git_remote_url: str
    version: str