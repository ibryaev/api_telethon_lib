from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ...types import UserIdUnion, ChatIdUnion

from ...client import ApiTelethon as ApiTelethonDefault
from ...exceptions import ApiTelethonIntegrationError
from ...enums import Integrations

try:
    from aiogram.types import User, Chat
except ImportError:
    raise ApiTelethonIntegrationError('aiogram')


class ApiTelethon(ApiTelethonDefault):

    async def get_user_agm(self, id_or_username: UserIdUnion) -> User:
        """
        Find user by his ID or username.
        """
        user_dict = await self.get_user(
            id_or_username=id_or_username,
            integration=Integrations.AIOGRAM,
            return_raw=False
        )
        return User(**user_dict)

    async def get_chat_agm(self, id_or_username: ChatIdUnion) -> Chat:
        """
        Find supergroup by his ID or username.
        """
        chat_dict = await self.get_chat(
            id_or_username=id_or_username,
            integration=Integrations.AIOGRAM,
            return_raw=False
        )
        return Chat(**chat_dict)