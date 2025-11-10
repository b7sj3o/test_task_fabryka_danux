#!/bin/bash
set -e

if [ ! -f "/app/.seed_done" ]; then
  echo "Seeding database with data..."
  python -m app.scripts.load_all_from_csv
  touch /app/.seed_done
  echo "✅ Seeding completed."
else
  echo "✅ Seed already done. Skipping."
fi

echo "Starting FastAPI..."
exec uvicorn app.main:app --host 0.0.0.0 --port 8000
