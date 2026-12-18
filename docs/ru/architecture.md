# Как SHMAX передаёт сообщения и хранит данные

[English](../en/architecture.md) · [Все инструкции](README.md)

Контейнер можно заменить при обновлении. База, сеансы и настройки остаются в [каталоге данных на сервере](data-persistence.md).

## Диаграмма потоков сообщений

```mermaid
flowchart TD
    MAX[MAX account] <--> MN[MAX direct / proxy / own Xray]
    MN <--> PMAX[PyMax adapter]
    PMAX <--> BR[Bridge engine + group grants]
    BR <--> Q[Durable per-destination queue + mapping]
    Q <--> TG[aiogram adapter]
    TG <--> TN[Telegram direct / proxy / own Xray]
    TN <--> API[Telegram Bot API]
    API <--> G1[Team forum groups and selected chats]
    API <--> GA[Admin overview with automatic topics]
```

## Диаграмма хоста

```mermaid
flowchart TD
    D[Debian 13] --> DOCKER[Docker]
    D --> HOSTD[shmax-hostd: ограниченный host-хелпер, unix-сокет]
    D --> BOOT[shmax-boot.service: ожидание bind-адреса, публикация порта, readiness]
    DOCKER --> C[Контейнер SHMAX: веб + мост]
    D --> OPT[/opt/shmax: деплой/]
    D --> VAR[/var/lib/shmax: постоянные данные/]
```

## Компоненты (роль / доверенная граница / состояние / что ломается)

| Компонент | Роль | Граница доверия | Состояние | Симптомы отказа |
|---|---|---|---|---|
| Веб-фронтенд (React/Vite) | UI | браузер пользователя | нет (SPA) | не грузится → проверьте статик (A12) |
| FastAPI backend | API, сессии, CSRF | держит сессии админа | SQLite + SecretStore | 401/403, 5xx |
| SQLite + SQLAlchemy + Alembic | хранение | только контейнер | `db/shmax.db` | ошибки миграций |
| SecretStore | AES-256-GCM секреты | мастер-ключ в `secrets/` | `secrets/` | «secret not found» |
| MAX-адаптер (PyMax) | вход в MAX | аккаунт MAX | `sessions/max/` | DEGRADED MAX, 2FA-запросы |
| Telegram-адаптер (aiogram) | бот | Bot API | настройки и runtime; файловой сессии нет | 401/409, poller |
| Member-sync (Telethon) | импорт участников существующим ботом | MTProto, проверка bot ID | сессия только в памяти; API Hash в SecretStore, участники в БД | неполный импорт; мост продолжает работу |
| Telegram-сеть | выбор подключения | прокси/Xray | state | соответствующее подключение DOWN |
| Xray-процесс | локальный SOCKS | 127.0.0.1:порт | временный файл конфигурации 0600 | Telegram через Xray недоступен |
| Очередь + mapping + echo-registry | постоянные попытки доставки и идемпотентность; неоднозначный результат требует проверки | внутренняя | таблицы БД | дубли, потеря ответов |
| ACL | fail-closed | внутренняя | `telegram_users`, `telegram_group_access` | «не могу писать в MAX» |
| Watchdog/супервизоры | состояние связи, один обработчик обновлений | внутренняя | `state/watchdogs.json` | DEGRADED без повторного подключения |
| Установщик | Файлы приложения | root на сервере | `/opt/shmax` | Ошибка установки |
| shmax-hostd | операции на сервере | unix-сокет 0660, без произвольных команд | нет | «host helper unavailable» |
| Update-сервис | GitHub Releases | только доверенные источники | `settings` в БД | «не удалось проверить» |
| Backup manager | копии | читает `/var/lib/shmax` | `backups/*.shmax` 0600 | пустая копия |
| Автозапуск | запуск после перезагрузки | root, docker CLI | нет | недоступен после перезагрузки |

Подробности подсистем: [../architecture.md](../architecture.md)
(исторический документ), [updates.md](updates.md),
[backups.md](backups.md).


## Синхронизация участников

Для поиска участников бот использует MTProto. Изменения членства поступают через `chat_member`. Новые пользователи получают `read_only`. Для отправки потребуется одобрение. API Hash хранится в SecretStore, а сеанс синхронизации остаётся в памяти. [Настройка и ограничения](telegram-group.md#автоматическое-обнаружение-участников).

Сеть MAX независима от Telegram: direct, HTTP, SOCKS5 или Xray; см. [сеть MAX](max-network.md). Вспомогательный клиент не принимает обновления и не заменяет
aiogram poller. Он проверяет идентичность бота, отключается при завершении/отмене;
запуски сериализованы. Страницы до 200 участников, максимум 20 000, таймаут 180 с;
один FloodWait до 30 с допускает одну повторную попытку. Превышение предела или
частичный результат не выдаются за успех. После подключения группы синхронизация запускается в фоне, при восстановлении после запуска она ждёт 10 секунд. Постоянного опроса списка нет.

### Локальное имя автора Telegram → MAX

Мост читает сохранённый `telegram_users.nickname` из репозитория пользователей перед постановкой доставки в очередь. Каноническая атрибуция выбирает локальную подпись, затем Telegram display name, затем @username и безопасное запасное имя. Текст, ответ и caption используют один префикс `[Анна]: текст`; повтор доставки сохраняет выбранную подпись. MAX → Telegram использует прежнее разрешение MAX-автора.

## Перенос состояния

Portable UI → CSRF/owner API → disk-backed authenticated staging → hostd job ID
→ stop/migrate/swap/start/readiness → rollback при сбое. Каталог /var/lib/shmax
не заменяется целиком: сохраняется inode Docker mount, меняются только постоянные
подкаталоги. Deployment .env/compose нового хоста не импортируются.
См. [восстановление](restore.md) и [медиа](media.md).

## v0.2.0

Настройки маршрутов, подписей источника/автора и прав отправки задаются отдельно по Telegram-группам. Один чат MAX может иметь несколько назначений; админский обзор создаёт темы автоматически. Постоянные задания и соответствия сообщений разделены по назначениям; альбомы сохраняют состав и тему в каждой группе. Сеть MAX настраивается независимо от Telegram. См. [группы и права](multi-group.md), [сеть MAX](max-network.md), [медиа](media.md).
