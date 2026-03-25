# CloudComputing-Phase2 Microservices

This version turns the Phase 2 pipeline into 4 containerized services:
- preprocessing-service
- detection-service
- window-service
- api-gateway

## Local Python run
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run_phase2.py --input raw/us101_input.csv --max-per-type 100
```

## Docker run
```bash
docker compose up --build -d
curl -X POST http://localhost:8000/run-all -H "Content-Type: application/json" -d '{"input_path":"/app/raw/us101_input.csv","max_per_type":100}'
```
