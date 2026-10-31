from __future__ import annotations
from typing import Literal, TYPE_CHECKING

if TYPE_CHECKING:
    from ..types import UserId, UserUsername, UserIdOrUsername
    from ..models import DictUser, DictUserAiogram

from aiohttp import ClientSession

from ..exceptions import ApiTelethonHttpError


class ApiTelethonBase:
    def __init__(
        self,
        protocol: Literal['http', 'https'] = 'http',
        url: str = '127.0.0.1:8000'
    ) -> None:
        self._url: str = protocol + '://' + url.rstrip('/') + '/'

    @property
    def _url_user(self) -> str:
        return f'{self._url}user/'

    @staticmethod
    def _handle_error(data: dict) -> None:
        error_message: str = ''

        if 'error' in data['detail']:
            error_message = data['detail']['error']['message']
        else:
            error_message = data['detail'][0]['msg']

        raise ApiTelethonHttpError(error_message)

    @staticmethod
    def _return_data(data: dict) -> dict:
        if 'result' in data:
            return data['result']
        return data

    async def _request(self, url: str) -> dict:
        async with ClientSession() as session:
            async with session.get(url) as response:
                data = await response.json()

                if response.status != 200:
                    self._handle_error(data)

                return self._return_data(data)


    async def _ping(self) -> bool:
        url: str = self._url
        return await self._request(url)

    async def _get_user(self, uid: UserIdOrUsername) -> DictUser:
        url: str = self._url_user + str(uid)
        return await self._request(url)

    async def _get_user_aiogram(self, uid: UserIdOrUsername) -> DictUserAiogram:
        url: str = self._url_user + str(uid) + '/' + 'aiogram'
        return await self._request(url)

    async def _get_user_id(self, username: UserUsername) -> UserId:
        url: str = self._url_user + username + '/' + 'id'
        return await self._request(url)

    async def _get_user_username(self, id: UserId) -> UserUsername:
        url: str = self._url_user + str(id) + '/' + 'username'
        return await self._request(url)

    async def _get_user_usernames(self, uid: UserIdOrUsername) -> list[UserUsername]:
        url: str = self._url_user + str(uid) + '/' + 'usernames'
        return await self._request(url)


    async def ping(self):
        return await self._ping()

    async def get_user(self, uid: UserIdOrUsername):
        return await self._get_user(uid)

    async def get_user_aiogram(self, uid: UserIdOrUsername):
        return await self._get_user_aiogram(uid)

    async def get_user_id(self, username: UserUsername):
        return await self._get_user_id(username)

    async def get_user_username(self, id: UserId):
        return await self._get_user_username(id)

    async def get_user_usernames(self, uid: UserIdOrUsername):
        return await self._get_user_usernames(uid)

class ApiTelethon(ApiTelethonBase):
    pass