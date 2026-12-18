# Changelog

Все заметные изменения в проекте фиксируются в этом файле.
Формат основан на [Keep a Changelog](https://keepachangelog.com/ru/1.1.0/), проект следует [Semantic Versioning](https://semver.org/lang/ru/).

## [1.1.0] - 2026-12-16
### Added
- Добавлено обратно совместимое улучшение сервиса для демонстрации релиза и отката.

## [1.0.0] - 2026-12-16
### Added
- Контейнеризация сервиса (`Dockerfile`, `compose.yaml`, `compose.prod.yaml`).
- Автоматический CI/CD в GitHub Actions: проверка Ruff, автотесты pytest с PostgreSQL, публикация образов в GHCR.
- Эксплуатационная документация (`README.md`, `RUNBOOK.md`).