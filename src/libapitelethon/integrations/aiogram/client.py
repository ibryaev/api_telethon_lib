from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ...types import UserIdOrUsername

from ...exceptions import IntegrationNotInstalledError
from ...client import ApiTelethonBase

try:
    from aiogram.types import User
except ImportError as exc:
    raise IntegrationNotInstalledError(
        "Для интеграции c aiogram установите: pip install 'libapitelethon[aiogram]'"
    ) from exc


class ApiTelethonAiogram(ApiTelethonBase):
    async def get_user_aiogram(self, uid: UserIdOrUsername) -> User:
        return User(**await self._get_user_aiogram(uid))