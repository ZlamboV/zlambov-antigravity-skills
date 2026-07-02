---
name: deploy-changes
description: Інструкція щодо деплою змін на сервер. Використовуй цей скіл, щоб зрозуміти, як код потрапляє на сервер через GitHub Actions та як діагностувати проблеми з деплоєм.
---

# Автоматичний деплой (CI/CD) та логіка роботи

Цей проєкт налаштовано з використанням **Continuous Deployment (CD) через GitHub Actions** та **Zero-Downtime Deployment через Traefik**. 
ШІ-агентам **БІЛЬШЕ НЕ ПОТРІБНО** вручну підключатися до сервера по SSH для стандартного оновлення коду.

## Як працює деплой (Нова логіка)

1. **Staging (Тестове середовище):**
   - Коли ви робите `git push` в гілку `staging`, GitHub Actions автоматично тестує код і деплоїть його на сервер у папку `/home/antonzaiets/timesheet-staging`.
   - На сервері виконується скрипт `./scripts/deploy_staging.sh`, який використовує файл `docker-compose.staging.yml`.
   - Всі сервіси `staging` доступні через Traefik за адресою `https://staging.andros.eurosupport.group`.

2. **Production (Бойове середовище):**
   - Коли ви робите `git push` в гілку `main`, GitHub Actions автоматично тестує код і деплоїть його на сервер у папку `/home/antonzaiets/timesheet-automation`.
   - На сервері виконується скрипт `./scripts/deploy_production.sh`, який:
     1. Робить бекап бази даних у папку `backups/`.
     2. Оновлює код (`git pull`).
     3. Перезбирає образи та перезапускає контейнери за допомогою `docker-compose.prod.yml` БЕЗ зупинки бази даних.
   - Сервіси `production` доступні через Traefik за адресою `https://andros.eurosupport.group`.

## Що робити ШІ-Агенту для оновлення сайту?

Тобі достатньо просто закомітити та запушити зміни в потрібну гілку:
```bash
git add .
git commit -m "Опис змін"
git push origin main  # Або гілка staging
```
Після цього GitHub Actions зробить все автоматично. Тобі НЕ потрібно писати команди `gcloud compute ssh` для деплою!

## Коли все ж таки потрібен ручний SSH (`gcloud compute ssh`)?

Підключення до сервера по SSH залишається необхідним **лише для адміністративних задач та діагностики**:
1. **Перегляду логів Traefik (роутингу):** 
   `gcloud compute ssh sushi-bot-server --project=ai-support-bot-496915 --zone=europe-central2-a --command="sudo docker logs traefik"`
2. **Перегляду логів Production-контейнерів:**
   `gcloud compute ssh sushi-bot-server --project=ai-support-bot-496915 --zone=europe-central2-a --command="cd /home/antonzaiets/timesheet-automation && sudo docker compose -f docker-compose.prod.yml logs backend --tail=100"`
3. **Запуску міграцій бази даних:** (GitHub Actions не виконує міграції автоматично для безпеки даних)
   `gcloud compute ssh sushi-bot-server --project=ai-support-bot-496915 --zone=europe-central2-a --command="cd /home/antonzaiets/timesheet-automation && sudo docker compose -f docker-compose.prod.yml exec -T backend python scripts/migrate_document_tables.py"`

> **КРИТИЧНО ВАЖЛИВО:** База даних (`timesheet-db`) працює в окремому контейнері з постійним томом. **НІКОЛИ** не використовуй команду `docker compose down -v` на сервері! Це безповоротно знищить всі дані.
