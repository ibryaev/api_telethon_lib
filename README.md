# Asynchronous client library for [API Telethon](https://github.com/ibryaev/api_telethon)

Supports integration with telethon or aiogram.

## Installing

```Terminal
pip install api-telethon
```

To install integrations: `api-telethon[aiogram]`, `api-telethon[telethon]`.

## Using

```py
from asyncio import run
from api_telethon import ApiTelethon

async def main() -> None:
  tl = ApiTelethon(
    protocol='http',
    url='127.0.0.1:8000'
  )

  user_id = await tl.get_id('monk')
  usernames = await tl.get_usernames('unbrokensociety')
  print(user_id, usernames)

if __name__ == '__main__':
  run(main())
```

**Output:** 
```
7308887716 ['monk', 'unbrokensociety', 'crow']
```

It's also work with chats:

```py
from api_telethon import ApiTelethon, Integrations

  chat_username: str = '@borov_club_chat'
  chat_id = await tl.get_id(chat_username)
  chat = await tl.get_chat(chat_username, Integrations.TELETHON, return_raw=False)
  print(chat_id, chat['title'])
```

**Output:** 
```
2206828961 BOROV Chat 18+🥷
```

### Integrations

Aiogram as example:

```py
from api_telethon.integrations.aiogram import ApiTelethon

  user = await tl.get_user_agm('monk')
  print(user.full_name)
```

**Output:** 
```
Pavel Durov
```