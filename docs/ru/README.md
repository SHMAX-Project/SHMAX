# Руководство по SHMAX

[English](../en/README.md) · [Обзор проекта](../../README.md) · [Что изменилось в v0.2.1](../../release/v0.2.1/RELEASE_NOTES.ru.md)

Для первой проверки хватит одного чата MAX, закрытой группы Telegram и одного сотрудника, которому вы разрешите отвечать. [Проведите тестовый разговор](quick-start.md), прежде чем подключать остальные чаты.

## Подключить аккаунт и группу

| Задача | Инструкции |
| --- | --- |
| Решить, подойдёт ли SHMAX | [Как работает мост](overview.md) · [Примеры](use-cases.md) · [Когда нужен MAX на телефоне](max-without-phone.md) |
| Установить на сервер | [Debian 13 amd64](installation.md) · [Экспериментальная сборка для ARMv7](odroid-xu4-armv7.md) |
| Пройти мастер | [Первый вход](first-setup.md) · [Сеть MAX](max-network.md) · [Код и пароль MAX](max.md) |
| Подключить Telegram | [Сеть Telegram](telegram-network.md) · [Xray](xray.md) · [Бот](telegram-bot.md) · [Группа и темы](telegram-group.md) |
| Распределить переписку | [Привязки чатов](chats-routing.md) · [Права и подписи](users-acl.md) · [Несколько групп и обзор](multi-group.md) |

## Разобраться со сбоем

| Что вы заметили | Где искать причину |
| --- | --- |
| Текст пришёл без фото | [Вложения, альбомы и ограничения](media.md) |
| Ответ не дошёл | [Очередь и графики](dashboard.md) · [Журнал событий](event-journal.md) · [Технические журналы](logs.md) |
| Бот потерял связь | [Восстановление Telegram](telegram-recovery.md) · [Диагностика](diagnostics.md) |
| Панель недоступна после перезагрузки | [Автозапуск](reboot-startup.md) · [Восстановление работы](recovery.md) |
| Другая проблема | [Что проверить по симптомам](troubleshooting.md) · [Частые вопросы](faq.md) |

## Обслуживать сервер

- [Где хранятся данные](data-persistence.md) · [Безопасность](security.md) · [Резервные копии](backups.md) · [Перенос и восстановление](restore.md)
- [Обновление через панель и консоль](updates.md) · [Обновление из файла](local-update.md) · [Инструкции для автоматизации](../AI_ASSISTANT_GUIDE.ru.md)

## Разработка

[Архитектура](architecture.md) · [Локальная сборка](development.md) · [Проверки](testing.md) · [Подготовка выпуска](release-process.md) · [Первое развёртывание](deployment-story.md) · [Планы](roadmap.md)
