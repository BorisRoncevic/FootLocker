# Footlocker

Struktura mikroservisa za samostalno učenje i implementaciju.
Sve nove klase imaju samo `pass`, bez atributa, metoda i poslovne logike.
Prvobitni `backend/main.py` i frontend ostaju sa svojim postojećim kodom.

```text
backend/
├── main.py
├── contracts/
├── tests/
└── services/
    ├── auth/
    ├── users/
    ├── catalog/
    ├── inventory/
    ├── orders/
    ├── payments/
    └── notifications/
```

Svaki servis ima:

```text
app/
├── main.py
├── api/routes.py
├── core/config.py
├── dependencies.py
├── models.py
├── schemas.py
├── repositories.py
└── services.py
migrations/
Dockerfile
requirements.txt
```

- `models.py`: nazivi domenskih klasa.
- `schemas.py`: nazivi klasa za API zahteve i odgovore.
- `repositories.py`: nazivi klasa za pristup podacima.
- `services.py`: nazivi klasa za poslovnu logiku.
- Auth dodatno ima `security.py`, Payments i Notifications `providers.py`,
  a Notifications i `worker.py`.

Fajlovi bez klasa, Dockerfile i zahtevi za zavisnosti su prazni.
Novi servisi još nisu aplikacije koje mogu da se pokrenu.
