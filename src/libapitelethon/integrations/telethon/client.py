from __future__ import annotations
from typing import TYPE_CHECKING
from datetime import datetime

if TYPE_CHECKING:
    from ...types import UserIdOrUsername
    from ...models import DictUser

from ...client import ApiTelethonBase
from ...exceptions import IntegrationNotInstalledError

try:
    from telethon.types import User
    from telethon.types import (
        UserProfilePhoto,
        UserStatusOnline, UserStatusOffline, UserStatusRecently, UserStatusEmpty,
        RestrictionReason,
        EmojiStatus,
        Username,
        PeerColor
    )
except ImportError as exc:
    raise IntegrationNotInstalledError(
        "Для интеграции c telethon установите: pip install 'libapitelethon[telethon]'"
    ) from exc


class ApiTelethonTelethon(ApiTelethonBase):
    @staticmethod
    def _retranslate_data_to_user(data: DictUser) -> User:
        photo: UserProfilePhoto | None = None
        status: UserStatusOnline | UserStatusOffline | UserStatusRecently | UserStatusEmpty | None = None
        restriction_reason: RestrictionReason | None = None
        emoji_status: EmojiStatus | None = None
        usernames: list[Username] | None = None
        color: PeerColor | None = None
        profile_color: PeerColor | None = None

        if data.get('photo'): photo = UserProfilePhoto(data['photo'], 0)

        status_data = data.get('status')
        if status_data:
            status_type = status_data.get('type')
            if status_type == 'online':
                status = UserStatusOnline(datetime.fromtimestamp(status_data['expires']))
            elif status_type == 'offline':
                status = UserStatusOffline(datetime.fromtimestamp(status_data['was_online']))
            elif status_type == 'hidden':
                by_me = status_data.get('by_me', False)
                # Точно неизвестно, какой из трёх типов был, поэтому ставится Recently
                status = UserStatusRecently(by_me)
            elif status_type == 'empty':
                status = UserStatusEmpty()

        if data.get('restriction_reason'): restriction_reason = [RestrictionReason('all', r, '') for r in data['restriction_reason']]

        if data.get('emoji_status'): emoji_status = EmojiStatus(data['emoji_status'])

        if data.get('usernames'): usernames = [Username(u) for u in data['usernames']]

        if data.get('color'): color = PeerColor(data['color'])

        if data.get('profile_color'): profile_color = PeerColor(data['profile_color'])

        return User(
            id=data['id'],
            is_self=data.get('is_self'),
            contact=data.get('contact'),
            mutual_contact=data.get('mutual_contact'),
            deleted=data.get('deleted'),
            bot=data.get('bot'),
            bot_chat_history=data.get('bot_chat_history'),
            bot_nochats=data.get('bot_nochats'),
            verified=data.get('verified'),
            restricted=data.get('restricted'),
            min=data.get('min'),
            bot_inline_geo=data.get('bot_inline_geo'),
            support=data.get('support'),
            scam=data.get('scam'),
            apply_min_photo=data.get('apply_min_photo'),
            fake=data.get('fake'),
            bot_attach_menu=data.get('bot_attach_menu'),
            premium=data.get('premium'),
            attach_menu_enabled=data.get('attach_menu_enabled'),
            bot_can_edit=data.get('bot_can_edit'),
            close_friend=data.get('close_friend'),
            stories_hidden=data.get('stories_hidden'),
            stories_unavailable=data.get('stories_unavailable'),
            contact_require_premium=data.get('contact_require_premium'),
            bot_business=data.get('bot_business'),
            bot_has_main_app=data.get('bot_has_main_app'),
            bot_forum_view=data.get('bot_forum_view'),
            bot_forum_can_manage_topics=data.get('bot_forum_can_manage_topics'),
            bot_can_manage_bots=data.get('bot_can_manage_bots'),
            bot_guestchat=data.get('bot_guestchat'),
            bot_guard=data.get('bot_guard'),
            access_hash=data.get('access_hash'),
            first_name=data.get('first_name'),
            last_name=data.get('last_name'),
            username=data.get('username'),
            phone=data.get('phone'),
            photo=photo,
            status=status,
            bot_info_version=data.get('bot_info_version'),
            restriction_reason=restriction_reason,
            bot_inline_placeholder=data.get('bot_inline_placeholder'),
            lang_code=data.get('lang_code'),
            emoji_status=emoji_status,
            usernames=usernames,
            stories_max_id=None,
            color=color,
            profile_color=profile_color,
            bot_active_users=data.get('bot_active_users'),
            bot_verification_icon=data.get('bot_verification_icon'),
            send_paid_messages_stars=data.get('send_paid_messages_stars'),
            linked_community_id=data.get('linked_community_id'),
        )

    async def get_user(self, uid: UserIdOrUsername) -> User:
        return self._retranslate_data_to_user(await self._get_user(uid))