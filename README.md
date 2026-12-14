# MiniAgeOfEmpires

Prosta gra strategiczna czasu rzeczywistego (RTS) 2D stworzona w Pythonie przy użyciu biblioteki `pygame-ce`. Projekt zoptymalizowany pod słabszy sprzęt (np. Intel HD Graphics 6000, procesory dwurdzeniowe).

## Wymagania techniczne
- Python 3.10+
- `pygame-ce`

## Instalacja i uruchomienie
1. Zainstaluj zależności:
   ```bash
   pip install pygame-ce
   ```
2. Uruchom grę, wskazując plik mapy:
   ```bash
   python -m src.main --map assets/map2.json
   ```

## Struktura projektu
- `assets/`: Pliki map w formacie `.json`.
- `src/`: Główny kod źródłowy (logika, renderowanie, kamera, wejście).
- `tests/`: Zestaw testów jednostkowych (`pytest`).

## Architektura
Szczegółowy opis architektury, optymalizacji oraz struktury modułów znajduje się w pliku [ARCHITECTURE.md](ARCHITECTURE.md).
