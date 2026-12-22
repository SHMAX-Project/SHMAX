# Процесс релиза

[English](../en/release-process.md) · [Все инструкции](README.md)

Сейчас доступна стабильная версия [v0.2.2](https://github.com/SHMAX-Project/SHMAX/releases/latest). Для публикации и установки на рабочий сервер нужны отдельные решения владельца. Исторические документы v0.1.0/v0.1.1 описывают состояние на момент тех выпусков; их теги и артефакты не заменяются.

1. Зафиксировать чистый public HEAD с согласованным `backend/shmax/VERSION`, Python/frontend metadata и документацией. Приватная история, серверные данные, backup и signing key не входят в public repository.
2. Выполнить `bash scripts/build-release.sh "v$(cat backend/shmax/VERSION)" OUTPUT`. Нужны Python 3.12+, Node.js 22.x от 22.12 или 24.x, npm, Git и npm registry/cache. Builder экспортирует committed HEAD, проверяет VERSION и выполняет npm ci/build в изолированном экспорте; working dist/node_modules не используются.
3. Проверить `python scripts/check-release.py OUTPUT`, состав source/production архивов и соответствие проверенному runtime. При изменении только документации подтвердить неизменность application files; изменение кода требует соответствующих тестов.
4. Подписать стандартным `python scripts/sign-release.py OUTPUT --key PRIVATE_KEY_PATH`. Ключ остаётся в доверенной локальной среде; существующий публичный verification key не заменяется.
5. Проверить backend/frontend/browser и изолированный Debian upgrade/rollback/bootstrap. Подготовить RU/EN notes, installer, public key, changelog и validation без private/server metadata.
6. После разрешения владельца опубликовать исходники, неизменяемый тег и draft Release, загрузить и проверить assets; сделать выпуск stable/latest. Сверить публичную загрузку, подпись, manifest и source commit. Production обновляется отдельно штатным updater, а не git pull.

После публикации сверьте бейдж версии в обоих README, ссылки на установку, таблицу поддерживаемых версий и ответ GitHub Latest.

Архивы: `shmax-vX.Y.Z-source.tar.gz` (без frontend/dist), `shmax-vX.Y.Z.tar.gz` (с frontend/dist), `SHA256SUMS` и подпись, `release-manifest.json`, `build-info.json`. Tar/Gzip timestamps и владельцы нормализованы по commit timestamp. Build-date sidecar находится вне архивов. Actions packaging проверяет сборку и сохраняет runner artifacts; сам не публикует Release.

[Runbook v0.2.0](../../release/v0.2.0/PUBLICATION_RUNBOOK.md) · [Тесты](testing.md) · [Обновления](updates.md).
