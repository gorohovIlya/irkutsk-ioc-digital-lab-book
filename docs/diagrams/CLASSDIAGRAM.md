# Диаграмма классов

```mermaid
classDiagram
    direction TB

    %% Базовые сущности предметной области
    class User {
        +UUID id
        +String lastName
        +String firstName
        +String patronymic
        +String login
        -String passwordHash
        +DateTime updatedAt
        +Boolean isDeleted
        +getFullName() String
        +updateProfile(lastName, firstName, patronymic) void
        +resetPassword(newPassword) void
    }

    class Subdivision {
        +UUID id
        +String name
        +DateTime updatedAt
        +Boolean isDeleted
        +rename(newName) void
        +getExperiments() List~Experiment~
    }

    class Membership {
        +UUID id
        +UUID userId
        +UUID subdivisionId
        +String position
        +UserRole role
        +DateTime updatedAt
        +changePosition(newPosition) void
        +changeRole(newRole) void
    }

    class Experiment {
        +UUID id
        +UUID subdivisionId
        +String title
        +String projectName
        +String number
        +DateTime conductedAt
        +String goal
        +String comment
        +String result
        +DateTime updatedAt
        +Boolean isDeleted
        +addReagent(item: ExperimentReagent) void
        +removeReagent(itemId: UUID) void
        +attachFile(file: Attachment) void
        +removeFile(fileId: UUID) void
    }

    %% Разделение вещества на справочник и конкретную строку опыта
    class Reagent {
        +UUID id
        +String name
        +String casNumber
        +Float molarMass
        +Float density
        +String structureDiagram
        +DateTime updatedAt
        +getBasicInfo() String
        +getDiagram() String
    }

    class ExperimentReagent {
        +UUID id
        +UUID experimentId
        +UUID reagentId
        +UUID unitId
        +Float amountMol
        +Float massGrams
        +Float volumeCm3
        +DateTime updatedAt
        +Boolean isDeleted
        +calculateMass() Float
        +calculateVolume() Float
        +calculateDensity() Float
        +updateAmount(amount: Float) void
    }

    class MeasurementUnit {
        +UUID id
        +String name
        +String baseUnit
        +Float conversionFactor
        +convertToBase(value: Float) Float
        +updateUnit(name, baseUnit, factor) void
    }

    class Attachment {
        +UUID id
        +UUID experimentId
        +String fileName
        +String filePath
        +String sha256Checksum
        +DateTime uploadedAt
    }

    %% Вспомогательные сервисы и инфраструктура
    class IStorageRepository {
        <<interface>>
        +save(entity) void
        +findById(id: UUID) Object
        +deleteSoft(id: UUID) void
        +getModifiedSince(timestamp: DateTime) List
    }

    class ArchiveSyncService {
        +exportEncryptedZip(password: String) File
        +importAndCompare(archive: File, password: String) DiffResult
        +applySelectedChanges(approvedDiffs: DiffResult) void
    }

    class ExperimentFilterService {
        +filterBySubdivision(subdivisionId: UUID) List~Experiment~
        +filterByDateRange(start: DateTime, end: DateTime) List~Experiment~
        +searchByReagentCas(cas: String) List~Experiment~
    }

    class StatisticsService {
        +getSubdivisionProgress(subdivisionId: UUID) StatsReport
        +getReagentConsumption(reagentId: UUID) Float
    }

    %% Связи между классами
    User "1" -- "0..*" Membership : состоит в
    Subdivision "1" -- "0..*" Membership : включает
    Subdivision "1" *-- "0..*" Experiment : проводится в
    User "1..*" -- "0..*" Experiment : участвуют в
    Experiment "1" *-- "0..*" ExperimentReagent : содержит
    Experiment "1" *-- "0..*" Attachment : прикреплены
    Reagent "1" -- "0..*" ExperimentReagent : описывает свойства
    MeasurementUnit "1" -- "0..*" ExperimentReagent : измеряется в

    ArchiveSyncService ..> IStorageRepository : использует
    ExperimentFilterService ..> IStorageRepository : использует
    StatisticsService ..> IStorageRepository : использует
```
