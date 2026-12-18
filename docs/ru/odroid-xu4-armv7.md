# SHMAX на ODROID-XU4

[English](../en/odroid-xu4-armv7.md) · [Все инструкции](README.md)

Сборка для ARMv7 (`armhf`) экспериментальная. Испытания на физическом ODROID-XU4 ещё не завершены. Для обычной установки используйте [Debian 13 amd64](installation.md). Однострочный установщик рассчитан на эту архитектуру.

Для проверки на ODROID-XU4 с Debian 13 или Armbian учитывайте 2 ГиБ оперативной памяти. Следите за очередью и оставьте время на сборку Pillow и зависимостей.

| Этап | Пакеты |
| --- | --- |
| Сборка | `zlib1g-dev`, `libjpeg62-turbo-dev`, `libpng-dev`, `libtiff-dev`, `libwebp-dev`, `libfreetype6-dev`, `liblcms2-dev` |
| Запуск | `libjpeg62-turbo`, `libpng16-16t64`, `libtiff6`, `libwebp7`, `libfreetype6`, `liblcms2-2`, `zlib1g` |

Перед `apt autoremove` на Armbian проверьте список удаления. В него могут попасть нужные для запуска пакеты.
