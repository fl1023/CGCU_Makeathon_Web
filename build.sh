#!/bin/bash

echo "🚀 Deploying EEC Makeathon 2026 Website"
echo "========================================"
echo ""

# Collect static files
echo "📦 Collecting static files..."
python hackathon_site/manage.py collectstatic --noinput

# Run database migrations
echo "🔄 Running database migrations..."
python hackathon_site/manage.py migrate --noinput

echo ""
echo "✅ Build completed successfully!"
echo ""
