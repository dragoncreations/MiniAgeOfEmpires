# TODO - Mini Age of Empires (Zaawansowany rozwój - Izometria)

1. Rzut Izometryczny (Isometric Projection):
    * Przebudowa wzorów konwersji współrzędnych siatki na ekranowe (Screen <-> World) w Rendererze i InputHandlerze.
    * Zmiana renderowania kafelków na romby izometryczne zamiast płaskich kwadratów.
    * Dostosowanie pozycjonowania jednostek i budynków do siatki izometrycznej.

2. Mechanizm zaznaczania jednostek:
    * Obsługa wleczenia myszą (box selection) z uwzględnieniem współrzędnych izometrycznych.
    * Dodanie flagi `is_selected` do klasy Unit oraz rysowanie selekcji.

3. Mechanizm Pathfinding (A*):
    * Implementacja algorytmu A* na siatce kafelków.
    * Omijanie przeszkód (woda, budynki) w rzucie izometrycznym.

4. Zbieranie zasobów i ekonomia:
    * Logika zbierania złota przez robotników i aktualizacja stanu surowców.

5. Interfejs użytkownika (HUD):
    * Wyświetlanie zasobów na ekranie (Font) i panel akcji.

6. Dźwięki i optymalizacja:
    * Buforowanie powierzchni chunków mapy w Rendererze (zgodnie z początkowymi wymaganiami pod słabszy sprzęt).
    * Dodanie podstawowych efektów dźwiękowych (SFX).