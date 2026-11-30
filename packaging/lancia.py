"""Punto d'ingresso per PyInstaller (import assoluto: __main__.py usa import relativi)."""
import sys

from tutorprova.avvio import principale

if __name__ == "__main__":
    sys.exit(principale())
