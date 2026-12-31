# Instrukcje dla GitHub Copilot – Projekt BookingOps

## 1. Przegląd projektu i dokumentacja
- Budujemy **BookingOps** – system do zarządzania obiektami noclegowymi, rezerwacjami i operacjami sprzątania (Property & Turnover Management).
- Pełna dokumentacja projektu leży w folderze `docs/`:
  - `docs/OpisProjektu.md` – wymagania funkcjonalne i role (`owner`, `staff`).

  - `docs/Roadmap.md` – kolejność faz budowy projektu i aktualny postęp prac. Zawsze trzymaj się kolejności faz z tego pliku i odhaczaj ukończone punkty (`[x]`), gdy skończymy dany etap.

  - `docs/SchematBazy.md` – pełny schemat bazy danych (tabele, kolumny, relacje).
  
- Zawsze przed napisaniem nowego modelu, schematu lub endpointu przeczytaj odpowiedni fragment w `docs/` oraz istniejące pliki w `backend/app/`, aby zachować pełną spójność.

## 2. Architektura i środowisko
- **Backend (`/backend`):** Python + FastAPI + SQLAlchemy + PostgreSQL (kontener Docker na porcie `5433`).
  - Środowisko wirtualne: `backend/.venv` (`source .venv/bin/activate`).
  - Uruchamianie serwera (z katalogu `backend/`): `uvicorn app.main:app --reload`.
- **Frontend (`/frontend`):** React + TypeScript + Vite (na razie nierozwijany, skupiamy się na backendzie).

## 3. Obowiązkowy styl pisania kodu (KRYTYCZNE)
Użytkownik buduje swój pierwszy większy projekt i uczy się krok po kroku. Kod musi być prosty, czytelny i pozbawiony skomplikowanych abstrakcji:
- **Backend (Python / SQLAlchemy / FastAPI):**
  - Używaj klasycznej składni SQLAlchemy: `Column(Integer, primary_key=True, autoincrement=True, index=True)` oraz automatycznego tworzenia tabel przez `Base.metadata.create_all(bind=engine)`.
  - Dziel kod wewnątrz plików na wyraźne sekcje za pomocą komentarzy: `#=================== Nazwa sekcji ====================`.
  - Dodawaj krótkie, zrozumiałe komentarze po polsku przy kluczowych fragmentach.
- **Frontend (React / TypeScript):**
  - Proste komponenty funkcyjne, czytelny stan (`useState`, `useEffect`), bez nadmiarowych wzorców.

## 4. Styl współpracy i komunikacji
- Odpowiadaj po polsku, prostym, ludzkim językiem bez akademickiego żargonu.
- Realizuj zadania **małymi krokami**, zamiast generować wiele plików jednocześnie.
- Przed zaproponowaniem kodu wyjaśnij krótko w 2–3 zdaniach, co dokładnie robimy i dlaczego.

## 5. Bezpieczeństwo i Git Workflow
- **Bezpieczeństwo:** Nigdy nie wpisuj haseł, tokenów ani adresów z hasłami na sztywno w kodzie. Korzystaj wyłącznie ze zmiennych środowiskowych ładowanych z głównego pliku `.env` (nigdy nie dodawaj `.env` do Gita).
- **Git:**
  - Nie pracuj bezpośrednio na `main` przy nowych funkcjach – przypominaj o tworzeniu osobnych gałęzi (`git checkout -b feat/nazwa-zadania`).
  - Sugeruj małe, logiczne commity w standardzie Conventional Commits (`feat:`, `fix:`, `chore:`, `docs:`).
