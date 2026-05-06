# Pokémon Data Warehouse — Bronze to Silver

## Overview
This project implements a data pipeline that extracts data from the **PokeAPI**, processes it using **Python** inside a **Docker** container, and delivers structured **CSV files** modeled as **Dimension Tables** — the foundation of a Star Schema architecture.

## Architecture
The pipeline follows the **Medallion Architecture** pattern:

- **Bronze** — Raw data extracted directly from the PokeAPI
- **Silver** — Cleaned and structured data saved as Dimension Tables

## Data Model
Star Schema with 3 dimension tables:

| Table | Columns |
|---|---|
| `dim_pokemon` | pokemon_id, name, height, weight |
| `dim_types` | type_id, type_name |
| `dim_stats` | pokemon_id, hp, attack, defense, special_attack, special_defense, speed |

## Project Structure

```
desafio_pokeapi/
├── data/               # Generated CSV files
├── main.py             # Python script
├── requirements.txt    # Project dependencies
└── Dockerfile          # Docker configuration
```

## How to Run

**1. Build the image**

```bash
docker build -t pokemon-dw .
```

**2. Run the container**

```bash
docker run --rm -v "$(pwd)/data:/app/data" pokemon-dw
```

**3. Output**

Three CSV files will be generated in the `data/` folder:
- `dim_pokemon.csv`
- `dim_types.csv`
- `dim_stats.csv`

## Technologies

- Python 3.13
- Pandas
- Requests
- Docker
