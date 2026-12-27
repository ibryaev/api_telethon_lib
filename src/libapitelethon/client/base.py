from __future__ import annotations
from typing import (
    Literal, Any, Self, Final,
    final
)
from dataclasses import dataclass, field

from aiohttp import (
    ClientSession, ClientTimeout,
    ContentTypeError
)

from ..types import (
    Id, Username, IdOrUsername,
    UserIdUnion, ChatIdUnion,
)
from ..exceptions import ApiTelethonValidationError, ApiTelethonContentTypeError
from .. import enums


@dataclass
class ApiTelethonBase:

    protocol: Final[Literal['http', 'https']] = field(default='http')
    """API URL Protocol"""
    url: Final[str] = field(default='127.0.0.1:8000')
    """API URL"""
    root_path: Final[str | None] = field(default=None)
    """API URL Root path (if there's one)"""
    timeout: Final[float] = field(default=10.0)
    """Requests timeout time"""
    #base_url: str # Implemented as property method

    def __post_init__(self) -> None:
        """
        Construct a full URL because the root path param can be None.
        """
        base_url: str = self.protocol + '://' + self.url.rstrip('/') + '/' # example: https://example.com/
        if self.root_path:
            base_url = base_url + self.root_path.strip('/') + '/' # example: https://example.com/api/
        self._base_url = base_url

        self._session: ClientSession | None = None
        self._timeout: ClientTimeout = ClientTimeout(total=self.timeout)

    @property
    def base_url(self) -> str:
        """API Full url (protocol + url + root path). Also contains slash symbol at the end. E.g.: https://example.com/api/"""
        # This property is need to add the doc-string for the full url param
        return self._base_url


    async def __aenter__(self) -> Self:
        if self._session is None or self._session.closed:
            self._session = ClientSession(
                base_url=self.base_url,
                timeout=self._timeout,
                headers={
                    'Content-Type': 'application/json',
                    'Accept': 'application/json'
                }
            )
        return self

    async def __aexit__(self, exc_type, exc, tb) -> None:
        if self._session and not self._session.closed:
            await self._session.close()


    @staticmethod
    def _catch_error(request_result: dict[str, Any]) -> None:
        """
        Extract from a `['detail'][0]` param params `['msg']` and a `['ctx']['error']` (if there's one).
        """
        error_message: str = ''
        
        if 'detail' in request_result:
            if isinstance(request_result['detail'], list):
                error = request_result['detail'][0]
                error_message = error['msg']
                if 'ctx' in error and 'error' in error['ctx']:
                    error_message += ' - ' + error['ctx']['error']
            error_message = request_result['detail']

        elif 'msg' in request_result:
            error_message = request_result['msg']
            if 'ctx' in request_result and 'error' in request_result['ctx']:
                error_message += ' - ' + request_result['ctx']['error']

        if error_message:
            raise ApiTelethonValidationError(error_message)

    async def _request(self, method: str, **json) -> dict[str, Any]:
        if self._session is None:
            raise RuntimeError('Session isn\'t initialized')

        if json:
            response = await self._session.post(url=method, json={k.replace('_', '-'): v for k, v in json.items()})
        else:
            response = await self._session.get(url=method)

        try:
            data: dict[str, Any] = await response.json()
        except ContentTypeError as e:
            raise ApiTelethonContentTypeError(e.request_info, e.history, status=e.status, message=e.message, headers=e.headers)

        self._catch_error(data)
        return data


    # GET

    @final
    async def _ping(self) -> dict[str, Any]:
        async with self as tl:
            result = await tl._request(enums.Methods.PING)
        return result

    @final
    async def _integrations(self) -> dict[str, Any]:
        async with self as tl:
            result = await tl._request(enums.Methods.INTEGRATIONS)
        return result

    # POST

    @final
    async def _get_user(
        self,
        id_or_username: UserIdUnion,
        integration: enums.Integrations,
        *,
        return_raw: bool
    ) -> dict[str, Any]:
        async with self as tl:
            result = await tl._request(
                method=enums.Methods.GET_USER,
                id_or_username=id_or_username,
                integration=integration.value,
                return_raw=return_raw
            )
        return result

    @final
    async def _get_chat(
        self,
        id_or_username: ChatIdUnion,
        integration: enums.Integrations,
        *,
        return_raw: bool
    ) -> dict[str, Any]:
        async with self as tl:
            result = await tl._request(
                method=enums.Methods.GET_CHAT,
                id_or_username=id_or_username,
                integration=integration.value,
                return_raw=return_raw
            )
        return result

    @final
    async def _get_id(self, username: Username) -> dict[str, Any]:
        async with self as tl:
            result = await tl._request(
                method=enums.Methods.GET_ID,
                id=username # Key 'id' is correct
            )
        return result

    @final
    async def _get_username(self, id: Id) -> dict[str, Any]:
        async with self as tl:
            result = await tl._request(
                method=enums.Methods.GET_USERNAME,
                id=id
            )
        return result

    @final
    async def _get_usernames(self, id_or_username: IdOrUsername) -> dict[str, Any]:
        async with self as tl:
            result = await tl._request(
                method=enums.Methods.GET_USERNAMES,
                id_or_username=id_or_username
            )
        return result