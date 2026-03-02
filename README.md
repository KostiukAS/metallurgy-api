# Metallurgy API

Цей репозиторій містить e-commerce API для керівництва металургійного виробництва, стандартизований до рівня "Commerce-Ready" згідно з практиками MLOps/DevOps.

## Налаштування (Environment Variables)

Для запуску застосунку необхідно налаштувати наступні змінні оточення:
* `DB_HOST` - адреса бази даних (наприклад, localhost)
* `DB_PORT` - порт підключення (наприклад, 5432)
* `DB_NAME` - назва бази даних
* `DB_USER` - користувач бази даних
* `DB_PASSWORD` - пароль користувача

## Запуск та Тестування (One-Command Build)
Тести запускаються стандартною командою `pytest` у корені проєкту:
\`\`\`bash
pytest
\`\`\`

### 1. Health Check
* **Успішне підключення (200 OK):**
  ![Health Check 200](./scr_2.png)

* **БД недоступна (503 Service Unavailable):**
  ![Health Check 503](./scr_3.png)

### 2. Структуроване логування (JSON)
Приклад логів під час запуску застосунку та накочення міграцій:
![App start](./scr_1.png)

### 3. Graceful Shutdown
Повідомлення про плавне завершення після отримання сигналу SIGTERM (або SIGINT/Ctrl+C для Windows):
![Graceful Shutdown](./scr_4.png)
