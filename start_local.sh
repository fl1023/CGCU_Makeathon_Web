#!/bin/bash
set -e

cd "$(dirname "$0")/hackathon_site"

if [ ! -d "venv" ]; then
    /usr/bin/python3 -m venv venv
fi

echo "📦 Installing Python dependencies..."
./venv/bin/pip install --upgrade pip
./venv/bin/pip install -r requirements.txt

echo "🔄 Running local SQLite migrations..."
./venv/bin/python manage.py migrate --settings=hackathon_site.settings.local

echo "🚀 Starting local server at http://localhost:8000 ..."
./venv/bin/python manage.py runserver 0.0.0.0:8000 --settings=hackathon_site.settings.local
