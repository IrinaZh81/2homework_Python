import pytest
import sys
import os

# Добавляем текущую директорию в путь Python
sys.path.insert(0, os.path.dirname(__file__))

if __name__ == "__main__":
    # Запускаем тест напрямую
    pytest.main([
        "test_sauce_demo_purchase.py",
        "-v",
        "--tb=short"
    ])