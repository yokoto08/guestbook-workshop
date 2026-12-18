# Runbook — Guestbook

Аварийная и эксплуатационная инструкция для сервиса `guestbook`.

## 1. Проверка состояния сервиса

```bash
docker compose -f compose.prod.yaml ps
curl -f http://localhost:8000/health