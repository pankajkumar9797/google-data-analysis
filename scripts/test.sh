#!/bin/bash
# Test Runner Script
# Usage: ./scripts/test.sh [type]

TYPE=${1:-all}
echo "Running $TYPE tests..."

case $TYPE in
    unit)
        pytest tests/unit/ -v
        ;;
    integration)
        pytest tests/integration/ -v
        ;;
    e2e)
        pytest tests/e2e/ -v
        ;;
    all)
        pytest tests/ -v --cov=src/data_intelligence
        ;;
esac

echo "Tests complete!"
