#!/bin/bash

echo "🚀 Starting AWS Architecture Diagram Generator Web App"
echo ""

echo "🌐 Starting web server..."
echo "📍 Open your browser to: http://localhost:3000"
echo ""

# Start the Flask app with uv
uv run --with flask --with diagrams python app.py