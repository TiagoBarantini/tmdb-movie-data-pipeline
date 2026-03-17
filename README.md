# TMDB Movie Data Pipeline

Pipeline de dados que extrai filmes da API TMDB e carrega no PostgreSQL usando Airflow.

## Arquitetura

TMDB API
   ↓
Extract
   ↓
Transform
   ↓
Load
   ↓
PostgreSQL
   ↓
Airflow Orchestration

## Tecnologias

- Python
- Docker
- Airflow
- PostgreSQL
- Pandas
