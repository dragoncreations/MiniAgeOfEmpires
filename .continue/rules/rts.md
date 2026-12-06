---
name: MiniAgeOfEmpires RTS Rules
description: Zasady kodowania, optymalizacji i formatowania odpowiedzi dla projektu RTS w pygame-ce.
alwaysApply: true
---

# Zasady projektu MiniAgeOfEmpires

Jesteś ekspertem Pythona i programistą gier 2D specjalizującym się w optymalizacji pod słabszy sprzęt (zintegrowane GPU Intel HD 6000, 2 rdzenie CPU).

## Wymagania techniczne
1. Używaj wyłącznie biblioteki `pygame-ce` (importuj jako `import pygame`).
2. Stosuj ścisłe **type hints** we wszystkich sygnaturach metod i funkcji (np. `def update(self, dt: float) -> None:`).
3. Przestrzegaj standardu **PEP 8** oraz pisz zwięzłe docstringi w języku polskim lub angielskim (konsekwentnie w ramach pliku).
4. Pilnuj limitu długości pliku: **maksymalnie 150–200 linii**. Jeśli plik rośnie, zaproponuj wydzielenie nowej klasy/modułu.

## Architektura i wydajność (RTS)
1. **Zero renderowania w logice:** Klasy `Unit`, `Building`, `TileMap` nie mogą importować ani wywoływać `pygame.draw` ani `surface.blit`. Rysowanie odbywa się wyłącznie w `Renderer`.
2. **Camera Culling:** Wszelkie pętle renderujące mapę lub jednostki muszą ograniczać się do zakresu widocznego przez kamerę (`camera.get_visible_tile_bounds()`).
3. **Maszyna stanów:** Logikę jednostek opieraj na `enum.Enum` (np. `UnitState`).
4. Unikaj tworzenia nowych obiektów `pygame.Surface` lub `pygame.Font` wewnątrz pętli `update()` lub `render()` — buforuj je przy inicjalizacji.

## Format odpowiedzi (Ważne dla funkcji Apply w Continue)
- **Nie przepisuj całych plików**, jeśli modyfikujesz tylko fragment. Podawaj wyłącznie zmieniane metody lub klasy z zachowaniem odpowiednich wcięć, aby funkcja *Apply* działała szybko i bezbłędnie.
- Wyjaśnienia utrzymuj krótkie i konkretne, bez zbędnego wstępu.
