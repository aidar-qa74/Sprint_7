# Sprint_7
# Автоматизированное тестирование API - сайта Яндекс.Самокат
Ссылка на сайт: https://qa-scooter.praktikum-services.ru/
## Структура проекта
 tests/ - папка с файлами тестов
 - test_create_courier.py- тесты регистариции курьера
 - test_create_order.py - тесты страницы заказа
 - test_get_order.py - тесты получения списка заказов
 - test_login_courier.py - тесты авторизации курьера

pages/ - папка с файлами страниц Page Object
 - courier_api.py - файл POM регистрации
 - order_api.py - файл POM страницы заказа

generate_data_user.py - генератор логина, пароля, имени курьера
data.py - данные заказа, URL-адреса, статус-коды, сообщения статус-кодов, сообщение успешного запроса
conftest.py - фикстуры 
requirements.txt - файл с внешними зависимостям