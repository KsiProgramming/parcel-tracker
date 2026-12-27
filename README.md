# parcel-tracker

A small service that records parcels and their tracking events, and works out what a delivery
costs.

## Run it

```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python -m parcel_tracker.server
```

The service listens on port 8080.

| Route | What it does |
|---|---|
| `GET /parcels?recipient=<name>` | Parcels addressed to a recipient |
| `POST /parcels` | Register a parcel |
| `POST /parcels/<id>/events` | Add a tracking event |
| `GET /parcels/<id>/quote` | Delivery price of a parcel |

Settings are read from `config.yml` (see `config.example.yml`).

## Test

```bash
pip install pytest
pytest
```
