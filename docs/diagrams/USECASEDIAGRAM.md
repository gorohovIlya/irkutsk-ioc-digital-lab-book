# Use-case диаграмма

```mermaid
flowchart LR
    %% Акторы
    User(["👤 Научный сотрудник / Практикант"])
    Head(["👔 Руководитель подразделения"])
    Storage[("💾 Внешний носитель / Сервер")]

    %% Границы системы
    subgraph System ["Система «Электронный лабораторный журнал»"]
        direction TB

        UC_Auth(("Регистрация и авторизация"))
        UC_Profile(("Просмотр и редактирование профиля"))
        UC_CreateExp(("Создание и редактирование эксперимента"))
        UC_Reagents(("Ведение таблицы веществ и расчеты"))
        UC_Collab(("Совместная работа над экспериментом"))
        UC_ImportFiles(("Импорт данных из Excel / Origin"))
        UC_Export(("Выгрузка в зашифрованный архив с паролем"))
        UC_Diff(("Загрузка архива и ручной контроль изменений (Diff)"))
        UC_Filter(("Поиск и фильтрация экспериментов"))
        UC_Stats(("Просмотр статистики по подразделению"))
        UC_ManageGroup(("Управление составом и должностями подразделения"))
    end

    %% Связи обычного пользователя
    User --> UC_Auth
    User --> UC_Profile
    User --> UC_CreateExp
    User --> UC_Collab
    User --> UC_Export
    User --> UC_Diff
    User --> UC_Filter

    %% Включения (include)
    UC_CreateExp -.->|"&lt;&lt;include&gt;&gt;"| UC_Reagents
    UC_CreateExp -.->|"&lt;&lt;extend&gt;&gt;"| UC_ImportFiles

    %% Связи руководителя (наследует права пользователя + свои)
    Head ---|> User
    Head --> UC_Stats
    Head --> UC_ManageGroup

    %% Взаимодействие с внешней средой
    UC_Export --- Storage
    UC_Diff --- Storage
```
