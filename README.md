<picture>
  <source media="(max-width: 700px)" srcset="docs/assets/conversation-mobile.ru.svg">
  <img src="docs/assets/conversation.ru.svg" width="100%" alt="Клиент спрашивает о заказе в MAX. Анна отвечает в теме Telegram. Клиент получает ответ с её подписью в исходном чате.">
</picture>

<h1 align="center">SHMAX</h1>
<p align="center"><strong>Отвечайте на сообщения из MAX в темах Telegram</strong><br>Один аккаунт MAX на вашем сервере. Отдельная группа для каждой команды.</p>

<p align="center">
<a href="https://github.com/SHMAX-Project/SHMAX/releases/tag/v0.2.1"><img src="https://img.shields.io/badge/release-v0.2.1-2563eb" alt="Стабильный выпуск v0.2.1"></a>
<a href="https://github.com/SHMAX-Project/SHMAX/actions/workflows/ci.yml"><img src="https://github.com/SHMAX-Project/SHMAX/actions/workflows/ci.yml/badge.svg?branch=main" alt="CI"></a>
<a href="docs/ru/installation.md"><img src="https://img.shields.io/badge/Debian_13-amd64-A81D33" alt="Debian 13 · amd64"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/license-AGPL--3.0%2B-059669" alt="AGPL-3.0-or-later"></a>
</p>

<p align="center"><a href="#быстрый-старт">Установить</a> · <a href="docs/ru/use-cases.md">Сценарии</a> · <a href="#интерфейс">Интерфейс</a> · <a href="docs/ru/README.md">Инструкции</a> · <a href="README.en.md">English</a></p>

Клиент пишет в MAX, чтобы узнать, готов ли заказ. Анна видит вопрос в теме Telegram и отвечает, что заказ можно забрать до семи. Клиент получает ответ в том же чате MAX. Если в SHMAX включены подписи, он видит и имя сотрудника.

На схеме показан вымышленный разговор. На снимках ниже настоящий интерфейс с тестовыми данными.

## Подойдёт ли вам SHMAX

SHMAX работает на вашем сервере. Для ежедневной переписки сотрудникам достаточно Telegram. Владелец подключает обычный аккаунт MAX, подтверждает вход по номеру и при необходимости настраивает двухфакторную защиту в официальном приложении.

| Кому приходят сообщения | Как настроить | Что проверить |
| --- | --- | --- |
| Только вам | Создайте закрытую группу с отдельной темой для каждого чата | Разрешите себе отправку, даже если вы администратор Telegram |
| Двум отделам | Подключите разные группы к одному боту. Один чат можно направить в обе | Проверьте состав каждой группы и выберите, кто вправе отвечать в MAX |
| Дежурному администратору | Включите обзор и автоматическое создание тем для новых чатов | В обзор могут попасть личные сообщения. Приглашайте только тех, кому можно видеть весь аккаунт |

**Кто читает переписку, решает состав группы Telegram.** Запрет отправки в SHMAX не скрывает историю. Если сотрудник переходит в другой отдел, проверьте его членство в Telegram и отдельно пересмотрите права в SHMAX. Уже доставленные сообщения останутся в прежней группе.

[Как разделить команды](docs/ru/multi-group.md) · [Когда нужен официальный клиент MAX](docs/ru/max-without-phone.md)

## Быстрый старт

Для установки нужны **Debian 13 amd64** с systemd, curl, права root или sudo и доступ к обоим сервисам. Подготовьте [бота](docs/ru/telegram-bot.md) и закрытую [группу с темами](docs/ru/telegram-group.md). В BotFather отключите Privacy Mode. В группе дайте боту права отправлять сообщения и управлять темами.

```bash
curl -fsSL https://raw.githubusercontent.com/SHMAX-Project/SHMAX/main/install.sh | sudo bash
```

[Установщик](install.sh) скачает стабильный выпуск, проверит подпись и контрольные суммы, подготовит Docker с Compose и покажет одноразовую ссылку настройки.

1. Откройте ссылку и создайте локальную учётную запись владельца SHMAX. Для переноса действующей установки выберите [восстановление из копии](docs/ru/restore.md).
2. В [мастере](docs/ru/first-setup.md) войдите в MAX, сохраните токен бота и получите код подключения. Отправьте `/shmax_connect КОД` в теме **General** вашей группы, подставив код из панели.
3. Выберите один чат MAX и в разделе **Пользователи** разрешите одному участнику отвечать от имени этой группы.

[Подробная установка](docs/ru/installation.md) · [Проверка архива вручную](docs/ru/installation.md#ручная-установка-из-архива) · [Что изменилось в v0.2.1](release/v0.2.1/RELEASE_NOTES.ru.md) · [История версий](CHANGELOG.md)

### Первый работающий разговор

Попросите собеседника прислать в MAX короткое сообщение и фото. Найдите их в нужной теме Telegram. Ответьте на сообщение и попросите собеседника проверить ответ в MAX. Если фото пришло, а ответ потерялся, сначала проверьте [права отправителя в этой группе](docs/ru/users-acl.md), затем найдите попытку отправки в [журнале событий](docs/ru/event-journal.md).

## Интерфейс

На главной видно, подключены ли MAX и Telegram, сколько сообщений ждут отправки и какие группы работают. Если очередь начала расти, сравните время первых ошибок с графиками нагрузки за 15 минут или час. После перезапуска графики заполняются заново.

![Панель SHMAX: подключения, рабочие группы, очередь и графики ресурсов](docs/assets/screenshots/dashboard-desktop.png)

<details>
<summary><strong>Посмотреть маршруты чатов, права пользователей и мобильную версию</strong></summary>

### Какой чат куда попадает

![Привязки чатов MAX к темам Telegram](docs/assets/screenshots/chat-routing.png)

### Кто может отвечать

![Участники, роли и разрешения SHMAX](docs/assets/screenshots/users.png)

### Сеть и журнал событий

| Независимое подключение MAX | Поиск причин недоставки |
|---|---|
| ![Настройки сети MAX](docs/assets/screenshots/max-network.png) | ![Журнал событий SHMAX](docs/assets/screenshots/event-journal-desktop.png) |

[Графики за час](docs/assets/screenshots/dashboard-hour.png) · [Графики на телефоне](docs/assets/screenshots/mobile-resource-charts.png) · [Журнал на телефоне](docs/assets/screenshots/event-journal-mobile.png)

<p align="center"><img src="docs/assets/screenshots/mobile-dashboard.png" width="320" alt="Панель SHMAX на телефоне"></p>

[Как сделаны снимки](docs/assets/screenshots/README.md).

</details>

## Если сообщение не пришло

Для MAX и Telegram можно отдельно выбрать прямое соединение, HTTP, SOCKS5 или Xray. Если перестал работать один сервис, проверьте его подключение, очередь и [журнал](docs/ru/event-journal.md). После обрыва связи сервер иногда не знает, принял ли сервис сообщение. Сверьте переписку перед повторной отправкой, чтобы не создать дубликат.

SHMAX передаёт документы, поддерживаемые видео и альбомы из 2–10 фотографий из MAX в Telegram. [Проверьте ограничения вложений](docs/ru/media.md), если текст приходит без файла. Старую историю MAX мост автоматически не загружает. Данные SHMAX остаются на вашем сервере, сообщения проходят через MAX и Telegram.

[Помощь при сбоях](docs/ru/troubleshooting.md) · [Восстановление Telegram](docs/ru/telegram-recovery.md) · [Частые вопросы](docs/ru/faq.md) · [Безопасность](SECURITY.md)

## Обновления и сохранность данных

База, настройки и сеансы хранятся в `/var/lib/shmax` отдельно от контейнера. Сохраните [резервную копию](docs/ru/backups.md) и выполните `sudo shmax update`. Перед заменой версии SHMAX останавливает приложение и делает ещё одну копию. Если новая версия не запускается, он пытается вернуть прежний образ и данные. [Как проверить результат](docs/ru/updates.md).

Для переезда экспортируйте зашифрованный файл `.shmax`. Остановите старый экземпляр до [восстановления на новом сервере](docs/ru/restore.md). Один бот и аккаунт MAX должны работать только на одном сервере одновременно.

Установку и обновление проверяли на Debian 13 amd64. Сборки Docker для ARM64 и ARMv7 остаются экспериментальными. Проверки на физических устройствах ещё не завершены.

[Первый опыт эксплуатации](docs/ru/deployment-story.md) · [Планы](docs/ru/roadmap.md)

<details>
<summary><strong>Архитектура и проверки выпуска</strong></summary>

```mermaid
flowchart LR
    MAX["Аккаунт MAX"] <--> CORE["SHMAX на вашем сервере"]
    CORE <--> TG["Telegram-бот"]
    TG <--> A["Рабочая группа: темы чатов"]
    TG <--> B["Другая команда"]
    TG <--> ADMIN["Доверенный админский обзор"]
    WEB["Веб-панель: сеть, привязки, доступ"] --> CORE
```

Для v0.2.1 проверены подписанное обновление Debian 13 amd64, сохранность данных, принудительный откат на отдельном стенде и восстановление записи об обновлении после перезапуска. CI проверил код, сборку и документацию.

[Как проверяли выпуск](docs/ru/testing.md) · [Архитектура](docs/ru/architecture.md) · [Группы и права](docs/ru/multi-group.md)

</details>

## Документация и помощь

[Документация RU](docs/ru/README.md) · [English documentation](docs/en/README.md) · [Сообщить об ошибке](https://github.com/SHMAX-Project/SHMAX/issues/new/choose) · [Помочь проекту](CONTRIBUTING.md) · [Инструкции для агентов](docs/AI_ASSISTANT_GUIDE.ru.md)

В обращении укажите версию, направление передачи и время ошибки. Уберите токены, файлы сеансов и переписку.

Если с SHMAX вам стало проще вести переписку, буду рад звезде на GitHub.

SHMAX разрабатывается независимо от MAX и Telegram. [AGPL-3.0-or-later](LICENSE) · [Сторонние лицензии](THIRD_PARTY_NOTICES.md) · [Название и символика](TRADEMARKS.md).

Проект [Viacheslav Fomenko](https://github.com/viacheslav-fomenko). [Другие проекты для своей инфраструктуры](https://github.com/viacheslav-fomenko#choose-a-project).

