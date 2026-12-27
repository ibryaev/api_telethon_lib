from .users import UserId, UserUsername, UserIdUnion
from .chats import ChatId, ChatUsername, ChatIdUnion

from .proxy import Proxy
from .dict_ping import DictPing

from .telegram import Id, Username, IdOrUsername
from .aiogram import UserAiogram, ChatAiogram

from .api_results import (
    Result,
    ResultInt, ResultStr,# ResultBool,
    ResultDict, ResultListStr,
    ResultDictPing
)

__all__ = (
    'UserId', 'UserUsername', 'UserIdUnion',
    'ChatId', 'ChatUsername', 'ChatIdUnion',
    'Proxy', 'DictPing',
    'Id', 'Username', 'IdOrUsername',
    'UserAiogram', 'ChatAiogram',
    'Result',
    'ResultInt', 'ResultStr',# 'ResultBool',
    'ResultDict', 'ResultListStr',
    'ResultDictPing',
)