from __future__ import annotations
from typing import TYPE_CHECKING
from inspect import signature

if TYPE_CHECKING:
    from ...types import UserIdUnion, ChatIdUnion

from telethon import types # type: ignore[import-untyped]

from ...client import ApiTelethon as ApiTelethonDefault
from ...exceptions import ApiTelethonIntegrationError
from ...enums import Integrations

try:
    # from aiogram.types import User, Chat
    from telethon.types import User, Channel # type: ignore[import-untyped]
except ImportError:
    raise ApiTelethonIntegrationError('telethon')


class ApiTelethon(ApiTelethonDefault):

    def _allowed(cls):
        return set(signature(cls.__init__).parameters)

    def _from_dict(self, obj):
        """dict from TLObject.to_dict() -> TL object (recursievly)."""
        if isinstance(obj, list):
            return [self._from_dict(x) for x in obj]
        if not isinstance(obj, dict):
            return obj

        cls = getattr(types, obj.get("_", ""), None)
        if not isinstance(cls, type):
            return {k: self._from_dict(v) for k, v in obj.items()}

        allowed = self._allowed(cls)
        return cls(**{k: self._from_dict(v) for k, v in obj.items() if k != "_" and k in allowed})


    async def get_user_tl(self, id_or_username: UserIdUnion) -> User:
        """
        Find user by his ID or username.
        """
        user_dict = await self.get_user(
            id_or_username=id_or_username,
            integration=Integrations.TELETHON,
            return_raw=False
        )
        return User(**user_dict)

    async def get_chat_tl(self, id_or_username: ChatIdUnion) -> Channel:
        """
        Find supergroup by his ID or username.
        """
        chat_dict = await self.get_chat(
            id_or_username=id_or_username,
            integration=Integrations.TELETHON,
            return_raw=False
        )
        return chat_dict