#!/bin/bash
# Simple script to run the Educational Game

echo "=================================="
echo "  Educational Game Launcher"
echo "=================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null && ! command -v python &> /dev/null; then
    echo "❌ Python not found. Please install Python 3.8+"
    exit 1
fi

# Use python3 if available, otherwise python
if command -v python3 &> /dev/null; then
    PYTHON_CMD=python3
else
    PYTHON_CMD=python
fi

echo "Using: $PYTHON_CMD"
echo ""

# Check if main.py exists
if [ ! -f "main.py" ]; then
    echo "❌ main.py not found in current directory"
    exit 1
fi

# Check if config.json exists
if [ ! -f "config.json" ]; then
    echo "⚠️  config.json not found"
    echo "Creating example config..."
    cat > config.json << 'EOF'
{
  "questions": [
    {
      "type": "shape",
      "image": "images/circle.png",
      "answers": ["Square", "Triangle", "Circle"],
      "correct": "Circle"
    }
  ]
}
EOF
    echo "✅ Created basic config.json"
fi

# Check if images directory exists
if [ ! -d "images" ]; then
    echo "⚠️  images/ directory not found. Creating..."
    mkdir -p images
fi

# Check if sounds directory exists
if [ ! -d "sounds" ]; then
    echo "⚠️  sounds/ directory not found. Creating..."
    mkdir -p sounds
fi

# Check if assets need to be created
if [ ! -f "images/circle.png" ] || [ ! -f "sounds/correct.wav" ]; then
    echo ""
    echo "⚠️  Example assets not found"
    echo "Would you like to create them? (y/n)"
    read -r response
    if [[ "$response" =~ ^[Yy]$ ]]; then
        echo "Creating example assets..."
        $PYTHON_CMD create_example_assets.py
    fi
fi

echo ""
echo "🚀 Starting Educational Game..."
echo ""

# Run the game
$PYTHON_CMD main.py

echo ""
echo "Game closed. Thanks for playing!"
