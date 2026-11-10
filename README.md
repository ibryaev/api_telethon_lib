# LibAPITelethon

Асинхронный клиент для [ourempirecommunity/api_telethon](https://codeberg.org/ourempirecommunity/api_telethon), с интеграцией с aiogram и telethon. Work in progress.

## Установка

```Terminal
pip install libapitelethon
```

Для установки интеграций: `libapitelethon[aiogram]`, `libapitelethon[telethon]`.

## Использование

```py
from asyncio import run
from libapitelethon import ApiTelethon

async def main() -> None:
  th = ApiTelethon(
    protocol='http',
    url='127.0.0.1:8000'
  )

  user_id = await th.get_user_id('monk')
  print(user_id)

if __name__ == '__main__':
  run(main())
```

**Вывод:** `7308887716`

### С интеграцией

На примере с aiogram:

```py
from asyncio import run
from libapitelethon.integrations.aiogram import ApiTelethonAiogram

async def main() -> None:
  th = ApiTelethonAiogram(
    protocol='http',
    url='127.0.0.1:8000'
  )

  user = await th.get_user_aiogram('monk')
  print(user.full_name)

if __name__ == '__main__':
  run(main())
```

**Вывод:** `Pavel Durov`