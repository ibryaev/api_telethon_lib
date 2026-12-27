from __future__ import annotations
from typing import (
    Any, Literal,
    overload
)

from .base import ApiTelethonBase
from ..types import (
    UserIdUnion, ChatIdUnion,
    UserAiogram, ChatAiogram, DictPing,
    Id, Username, IdOrUsername
)
from ..exceptions import ApiTelethonDataError
from ..enums import Integrations


class ApiTelethon(ApiTelethonBase):

    @staticmethod
    def _extract_result(request_result: dict[str, Any]) -> Any:
        """
        Extract the `['result']` param from the request response.
        """
        if 'result' in request_result:
            return request_result['result']
        raise ApiTelethonDataError(request_result)


    # GET

    async def ping(self) -> DictPing:
        """
        Ping Server. Get API hosting info.
        """
        return self._extract_result(await self._ping())

    async def integrations(self) -> list[str]:
        """
        Supported Integrations. Get list of supported integrations. Check enum :class:`Integrations`.
        """
        return self._extract_result(await self._integrations())

    # POST

    @overload
    async def get_user(self, id_or_username: UserIdUnion, integration: Literal[Integrations.TELETHON], *, return_raw: bool) -> dict[str, Any]: ...

    @overload
    async def get_user(self, id_or_username: UserIdUnion, integration: Literal[Integrations.AIOGRAM], *, return_raw: bool) -> UserAiogram: ...

    async def get_user(
        self,
        id_or_username: UserIdUnion,
        integration: Integrations,
        *,
        return_raw: bool
    ) -> dict[str, Any] | UserAiogram:
        """
        Find user by his ID or username. Can return telethon user object or aiogram user object, depending on request :class:`Integrations`.
        """
        return self._extract_result(await self._get_user(
            id_or_username=id_or_username,
            integration=integration,
            return_raw=return_raw
        ))

    @overload
    async def get_chat(self, id_or_username: ChatIdUnion, integration: Literal[Integrations.TELETHON], *, return_raw: bool) -> dict[str, Any]: ...

    @overload
    async def get_chat(self, id_or_username: ChatIdUnion, integration: Literal[Integrations.AIOGRAM], *, return_raw: bool) -> ChatAiogram: ...

    async def get_chat(
        self,
        id_or_username: ChatIdUnion,
        integration: Integrations,
        *,
        return_raw: bool
    ) -> dict[str, Any] | ChatAiogram:
        """
        Find supergroup by his ID or username. Can return telethon channel object or aiogram chat object, depending on request :class:`Integrations`.
        """
        return self._extract_result(await self._get_chat(
            id_or_username=id_or_username,
            integration=integration,
            return_raw=return_raw
        ))

    async def get_id(self, username: Username) -> Id:
        """
        Instead of a entity's username, returns only their ID.
        """
        return self._extract_result(await self._get_id(username))

    async def get_username(self, id: Id) -> Username:
        """
        Instead of a entity's ID, returns only their username.
        """
        return self._extract_result(await self._get_username(id))

    async def get_usernames(self, id_or_username: IdOrUsername) -> list[str]:
        """
        Instead of a user's ID or username, returns only their usernames.
        """
        return self._extract_result(await self._get_usernames(id_or_username))