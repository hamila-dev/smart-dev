````markdown
```mermaid
erDiagram
    USER ||--o{ CARD : owns
    CARD {
        uuid id PK
        string email
        string nfc_uid
    }
    FLIGHT ||--o{ CARD : booked
    CARD {
        uuid id PK
        uuid user_id FK
        string destination
        string status
        timestamp created_at
    }
```
````