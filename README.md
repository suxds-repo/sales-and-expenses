# 📊 CourseworkPostgres
![Python](https://img.shields.io/badge/Python-3.11-blue)
![PyQt5](https://img.shields.io/badge/PyQt5-GUI-lightgrey)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-blueviolet)
![psycopg2](https://img.shields.io/badge/psycopg2-Driver-green)
![Desktop](https://img.shields.io/badge/Desktop-App-orange)

> Desktop-приложение для учета продаж и расходов с графическим интерфейсом,  
> реализованное на **Python + PyQt5** с использованием **PostgreSQL**.

Проект разработан в рамках курсовой работы и демонстрирует практическое применение:
- клиент-серверной архитектуры,
- работы с СУБД PostgreSQL,
- графического интерфейса на PyQt5,
- авторизации пользователей и формирования отчетов.

---

## ✨ Основные возможности

### 🔐 Авторизация и управление пользователями
- Аутентификация по логину и паролю
- Хранение паролей в виде хеша (SHA-1)
- Принудительная установка пароля при первом входе
- Проверка активности пользователя

---

### 🗂 Управление данными (CRUD)
Приложение позволяет работать со следующими таблицами базы данных:

- **Sales** — продажи  
- **Charges** — расходы  
- **Warehouses** — склады  
- **Expense Items** — статьи расходов  

Для каждой таблицы доступны операции:
- ➕ добавление записей
- ✏️ редактирование
- ❌ удаление

---

### 📈 Отчеты
Реализовано формирование отчетов на основе хранимых процедур PostgreSQL:

- **Доход за месяц** (месяц + год)
- **Доход за произвольный период**

Результаты отображаются в графическом интерфейсе.

---

### 📤 Экспорт данных
Экспорт содержимого таблиц в текстовые файлы:

- `output_sales.txt`
- `output_charges.txt`
- `output_warehouses.txt`
- `output_expense_items.txt`

---

## 🧱 Архитектура

Проект использует упрощённый подход **MVC (Model–View–Controller)**.

EditTables/
- EditSales/
  - Model.py — логика работы с БД
  - View.py — представление (GUI)
  - Dialog.py — диалоги добавления и редактирования


Аналогичная структура используется для остальных таблиц.

---

## 🛠 Технологический стек

- **Python 3**
- **PyQt5**
- **PostgreSQL**
- **psycopg2**
- **Qt SQL (QSqlDatabase)**

---

## ⚙️ Установка и запуск

### Клонирование репозитория
```bash
git clone https://github.com/suxds-repo/sales-and-expenses.git
cd sales-and-expenses
```

### Установка зависимостей
```bash
pip install pyqt5 psycopg2
```

В корне проекта создайте файл config.ini:
```ini
[Database]
host=localhost
port=5432
databasename=your_database
username=your_username
password=your_password
```

### Запуск приложения
```bash
python main.py
```

## 🗄 База данных

- **СУБД:** PostgreSQL  
- **Пользователи** хранятся в таблице `appuser`  
- **Отчеты** формируются с использованием хранимых процедур  

---

## 🎓 Назначение проекта

Проект предназначен для:

- учебных и демонстрационных целей;
- изучения работы с базой данных PostgreSQL;
- освоения разработки GUI-приложений на PyQt5.



