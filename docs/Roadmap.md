# BookingOps – Plan działania (Roadmap)

## Faza 0: Analiza i wymagania funkcjonalne
- [x] Spisanie user stories w `docs/REQUIREMENTS.md` (właściciel, organizacja, obiekty `Property`, jednostki `Unit`, rezerwacje `Booking` z blokadą kolizji, automatyczne zadania sprzątania `CleaningTask`, widok dla pracownika sprzątającego).

## Faza 1: Fundament i czysta baza
- [x] Repo na GitHubie, struktura `/backend`, `/frontend` i `.gitignore`.
- [x] Czysty PostgreSQL w `docker-compose.yml` (bez Redisa na start).

## Faza 2: Projektowanie szufladek na dane i obsługa błędów
- [ ] **Modele i schematy bazy danych:** Użytkownicy (`User`), firmy/organizacje (`Organization` + powiązanie ról właściciel/sprzątaczka), obiekty (`Property`), domki/pokoje (`Unit`), rezerwacje (`Booking`), zadania sprzątania (`CleaningTask`), cenniki/usterki. *(Uwaga: tabele tworzymy przez `Base.metadata.create_all(bind=engine)`, bez migracji Alembic).*
- [ ] **Kulturalna obsługa błędów i logowanie zdarzeń:** Czytelne komunikaty HTTP dla użytkownika (np. „Ten termin jest już zajęty”, „Brak dostępu”) oraz proste logowanie zdarzeń do konsoli/pliku.

## Faza 3: Zamykanie drzwi przed sąsiadami – bezpieczeństwo
- [ ] **Rejestracja i logowanie (Auth / JWT):** Aplikacja wie, kto aktualnie wysyła zapytanie.
- [ ] **Izolacja firm (Multi-tenancy):** Właściciel widzi i edytuje wyłącznie swoje obiekty i rezerwacje (twarde filtrowanie po organizacji/właścicielu).
- [ ] **Automatyczne testy (PyTest) + GitHub Actions:** Testy endpointów oraz test bezpieczeństwa sprawdzający, czy nie da się podejrzeć danych cudzej firmy.

## Faza 4: Serce aplikacji – walka o ten sam termin
- [ ] **Twarda blokada podwójnych rezerwacji:** Zabezpieczenie bezpośrednio na poziomie bazy PostgreSQL przed jednoczesną rezerwacją tego samego `Unit` w tym samym terminie.
- [ ] **Automatyczne sprzątanie (Transakcyjność):** Zapisanie rezerwacji (`Booking`) i utworzenie zadania sprzątania (`CleaningTask`) dzieją się w jednej transakcji (albo obie rzeczy naraz, albo żadna).

## Faza 5: Rzeczy dziejące się „po cichu” w tle
- [ ] **Powiadomienia e-mail w tle:** Użycie `BackgroundTasks` w FastAPI do wysyłki potwierdzenia rezerwacji bez blokowania odpowiedzi dla użytkownika.
- [ ] *(Opcjonalnie później)* Redis + worker do cyklicznych zadań (np. synchronizacja kalendarzy iCal z Booking.com).

## Faza 6: Wygląd, wrzucenie do internetu i wizytówka
- [ ] **Frontend (React + TypeScript):** Czytelny kalendarz dla właściciela oraz prosta lista zadań do odhaczenia dla personelu sprzątającego.
- [ ] **Wdrożenie na serwer (VPS + Docker):** Uruchomienie całości na serwerze produkcyjnym.
- [ ] **Dopracowane `README.md` na GitHubie:** Opis projektu, diagram tabel, zrzuty ekranu i instrukcja uruchomienia jednym poleceniem.
