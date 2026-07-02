---
name: gcp-mocking
description: Інструкції з реалізації Mock-класів для Google Cloud Services (Gmail API, Sheets API, GCS, Document AI) для локального тестування.
---
# Заглушки Google Cloud Services (GCP Mocking)

1. **Абстракція (Adapter Pattern)**:
   - Створюйте абстрактні інтерфейси для сервісів (наприклад, `BaseOCRService`, `BaseStorageService`, `BaseSheetsExporter`).
2. **Mock-класи**:
   - Для кожного реального сервісу напишіть Mock-реалізацію, яка активується, якщо в `.env` параметр `ENV=development`.
3. **Локальні дані**:
   - Mock-сервіси мають повертати статичні тестові дані або читати тестові файли (наприклад, повертати локальний JSON-файл оцифрованого табеля замість реального виклику Document AI).
