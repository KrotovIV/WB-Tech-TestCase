# Internet Shop API

REST API интернет-магазина на Django Rest Framework. Проект реализует полный цикл работы интернет-магазина: управление пользователями, товарами, корзиной и заказами с проверкой остатков и баланса.

##  Функционал

###  Пользователи
- Регистрация нового пользователя (с автоматическим созданием корзины)
- Авторизация (JWT токены)
- Просмотр профиля
- Пополнение баланса
- Выход из системы (blacklist refresh токенов)

###  Товары
- Просмотр списка товаров (доступно всем)
- Создание/редактирование/удаление товаров (только для администратора)
- Поля товара: название, описание, цена, количество на складе

###  Корзина
- Добавление товара в корзину
- Изменение количества товара
- Удаление товара из корзины
- Очистка корзины
- Просмотр содержимого корзины

###  Заказы
- Создание заказа из корзины с проверкой:
  - Наличия товаров на складе
  - Достаточности баланса пользователя
- Автоматическое списание средств и уменьшение остатков
- Очистка корзины после успешного заказа
- Просмотр истории заказов пользователя
- Детальное логирование всех операций

##  Технологический стек

- **Python 3.11+**
- **Django 4+**
- **Django REST Framework**
- **PostgreSQL**
- **JWT аутентификация** (djangorestframework-simplejwt)
- **Документация API** (drf-spectacular)
- **Docker + Docker Compose**
- **pytest** для тестирования
- **Логирование** в файл и консоль

##  Архитектура проекта


- **models** - описание структуры данных
- **serializers** - валидация входящих данных
- **services** - бизнес-логика (паттерн Service Layer)
- **views** - обработка запросов (наследуются от BaseServiceView)
- **urls** - маршрутизация

Базовые компоненты:
- `BaseService` - абстрактный класс для сервисов с обработкой ошибок
- `ServiceResult` - единый формат ответа от сервисов
- `BaseServiceView` - базовая вьюха для вызова сервисов
- Декораторы для автоматической документации API

##  Установка и запуск

### Предварительные требования
- Docker и Docker Compose
- Git

### Запуск проекта

1. Клонируйте репозиторий:
```bash
git clone
```

2. Создайте файл .env в корне проекта (пример в .env.example)

3. Запустите проект
```bash
docker compose up --build
```
4. Дождитесь, пока в консоли появится надпись:
```
✅✅✅ STARTING SERVER ✅✅✅
```

При первом запуске автоматически:

- Создастся база данных PostgreSQL
- Применятся миграции
- Запустятся тесты
- Стартует сервер на http://localhost:8000

### Создание суперпользователя

Для создания суперпользователя (админа) выполните команду:
```bash
docker exec -it shop_web python manage.py create_superuser --username <username> --email <email> --password <password> --first_name <first_name> --last_name <last_name>
```
Пример
```bash
docker exec -it shop_web python manage.py create_superuser --username admin --email admin@yandex.ru --password adminPassword --first_name adminFirstName --last_name adminLastName
```

### Документация API

После запуска проекта документация доступна по адресам:

- Swagger UI: http://localhost:8000/api/docs/
- ReDoc: http://localhost:8000/api/redoc/
- OpenAPI схема: http://localhost:8000/api/schema/

###  Примеры использования API
Регистрация пользователя
```bash
POST /users/register/
{
    "username": "john_doe",
    "email": "john@example.com",
    "password": "securepass123",
    "first_name": "John",
    "last_name": "Doe"
}
```

Авторизация
```bash
POST /users/login/
{
    "username": "john_doe",
    "password": "securepass123"
}
```

Добавление товара в корзину
```bash
POST /cart/add/
Authorization: Bearer <access_token>
{
    "id": 1,
    "amount": 2
}
```

Создание заказа
```bash
POST /orders/create/
Authorization: Bearer <access_token>
```
(Полный список всех типов запросов можно получить в http://localhost:8000/api/docs/)



### Тестирование
Тесты автоматически запускаются при старте контейнера. Для ручного запуска (при запущенном контейнере):
```bash
# Запуск всех тестов
docker compose exec web pytest -v
```
