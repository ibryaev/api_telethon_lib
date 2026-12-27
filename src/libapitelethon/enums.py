from __future__ import annotations
from enum import StrEnum


class Integrations(StrEnum):
    TELETHON = 'telethon'
    AIOGRAM = 'aiogram'

class Methods(StrEnum):
    PING = '/'
    """GET. Ping Server. Get API hosting info"""
    INTEGRATIONS = 'integrations'
    """GET. Supported Integrations. Get list of supported integrations. Check enum :class:`Integrations`"""
    GET_USER = 'get_user'
    """POST. Find user by his ID or username. Can return telethon user object or aiogram user object, depending on request :class:`Integrations`"""
    GET_CHAT = 'get_chat'
    """POST. Find supergroup by his ID or username. Can return telethon channel object or aiogram chat object, depending on request :class:`Integrations`"""
    GET_ID = 'get_id'
    """POST. Instead of a entity's username, returns only their ID"""
    GET_USERNAME = 'get_username'
    """POST. Instead of a entity's ID, returns only their username"""
    GET_USERNAMES = 'get_usernames'
    """POST. Instead of a user's ID or username, returns only their usernames"""