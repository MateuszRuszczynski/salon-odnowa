# Odnowa – strona salonu urody z czatem AI

[![CI](https://github.com/MateuszRuszczynski/salon-odnowa/actions/workflows/ci.yml/badge.svg)](https://github.com/MateuszRuszczynski/salon-odnowa/actions/workflows/ci.yml)

Strona salonu urody Odnowa w Pieniężnie z cennikiem, galerią efektów i asystentem, który odpowiada na pytania o zabiegi, ceny i pielęgnację na podstawie bazy wiedzy salonu.

![Strona salonu z otwartym czatem](.github/screenshot.jpg)

## Stack

- **Backend:** Python 3.14, FastAPI, Pydantic, Groq API, slowapi
- **Frontend:** Astro, Tailwind CSS, Motion, TypeScript
- **Jakość:** pytest, Vitest, ruff, mypy, astro check, pre-commit, GitHub Actions
- **Zależności:** uv, npm

## Jak to działa

```mermaid
flowchart LR
    B[Przeglądarka] -->|strona statyczna| F[FastAPI]
    B -->|POST /api/chat + historia| F
    K[(knowledge.md, pricing.json, faq.json, contact.json)] --> F
    F -->|zasady + baza wiedzy + historia| G[Groq API]
```

Astro buduje stronę do plików statycznych, które serwuje FastAPI. Jedyny dynamiczny element to czat: przeglądarka wysyła ostatnią część rozmowy, a serwer dokłada do niej instrukcje i bazę wiedzy, po czym pyta model.

## Uruchomienie

Wymagane: [uv](https://docs.astral.sh/uv/), Node.js 24 i klucz API z [Groq](https://console.groq.com/). Wszystkie komendy wykonuj z katalogu głównego projektu.

```bash
uv sync
cp .env.example .env
npm --prefix web ci
```

W pliku `.env` wpisz swój `GROQ_API_KEY`. Bez niego strona działa, a czat zwraca komunikat o niedostępności.

### Tryb deweloperski

W dwóch terminalach:

```bash
uv run uvicorn backend.main:app --reload
```

```bash
npm --prefix web run dev
```

Strona: http://localhost:4321 (zapytania `/api` trafiają do backendu na porcie 8000).

### Tryb produkcyjny

```bash
npm --prefix web run build
uv run uvicorn backend.main:app
```

Strona i API: http://127.0.0.1:8000. Katalog `web/dist` nie trafia do repozytorium, więc na serwerze trzeba wykonać build.

## Wdrożenie na Render

Plik `render.yaml` opisuje jedną darmową usługę, która serwuje stronę i API.

1. W panelu Render wybierz **New → Blueprint** i wskaż to repozytorium.
2. Podaj `GROQ_API_KEY`, gdy panel o niego poprosi.
3. Po wdrożeniu strona jest pod adresem `https://<nazwa>.onrender.com`. Kolejne pushe na `main` wdrażają się same, gdy przejdzie CI.

Adres strony do podglądu linków jest brany przy buildzie z `SITE_URL`, a bez niego z `RENDER_EXTERNAL_URL`, który ustawia Render. `NOINDEX=true` blokuje indeksowanie w Google; po zatwierdzeniu strony usuń tę zmienną z `render.yaml`.

## Konfiguracja

| Zmienna | Domyślnie | Znaczenie |
|---|---|---|
| `GROQ_API_KEY` | brak | klucz API Groq |
| `GROQ_MODEL` | `openai/gpt-oss-120b` | model odpowiadający na czacie |
| `GROQ_FALLBACK_MODEL` | `openai/gpt-oss-20b` | model zapasowy, gdy główny odmówi lub nie odpowie; pusta wartość wyłącza |
| `GROQ_REASONING_EFFORT` | `low` | `low`, `medium` lub `high`; pusta wartość dla modeli bez tej opcji |
| `CHAT_RATE_LIMIT` | `10/day` | limit zapytań z jednego adresu IP |
| `CHAT_DAILY_LIMIT` | `100/day` | wspólny limit dla wszystkich |
| `ALLOWED_ORIGINS` | `http://localhost:4321,http://127.0.0.1:8000` | domeny, które mogą wywoływać API z przeglądarki |

Ustawienia czyta `backend/config.py` (pydantic-settings): ze zmiennych środowiskowych, a potem z pliku `.env`. Tam też można zmienić `GROQ_MAX_TOKENS`, `GROQ_TEMPERATURE`, `GROQ_TIMEOUT_SECONDS` i `GROQ_MAX_RETRIES`. Błędny zapis limitu lub uszkodzony plik z danymi zatrzymuje aplikację przy starcie.

## API

`POST /api/chat`

```json
{ "messages": [{ "role": "user", "content": "Ile kosztuje lifting rzęs?" }] }
```

```json
{ "reply": "Lifting rzęs kosztuje 120 zł." }
```

| Kod | Kiedy |
|---|---|
| 413 | treść żądania większa niż 100 000 bajtów |
| 422 | niepoprawna lub za długa historia rozmowy |
| 429 | przekroczony limit zapytań |
| 503 | model jest niedostępny albo brakuje klucza |

Limity historii: 10 wiadomości, 12 000 znaków łącznie, 1000 znaków na pytanie. Interaktywna dokumentacja: http://127.0.0.1:8000/docs.

## Testy

```bash
uv run pytest --cov=backend
uv run ruff check .
uv run mypy backend tests
npm --prefix web run check
npm --prefix web test
uv run pre-commit install
```

Testy nie łączą się z Groq: odpowiedzi modelu udaje `httpx.MockTransport`. Te same sprawdzenia i build strony uruchamiają się w GitHub Actions.

## Decyzje projektowe

- **Backend zamiast wywołań z przeglądarki:** klucz API zostaje na serwerze, a limity da się wyegzekwować.
- **Cała baza wiedzy w prompcie, bez wyszukiwania (RAG):** baza mieści się w jednym krótkim pliku, więc indeks i embeddingi byłyby zbędną złożonością.
- **Historia rozmowy po stronie przeglądarki:** serwer nie przechowuje rozmów i nie potrzebuje bazy danych. Historię można sfałszować, dlatego rola `system` jest odrzucana, a rozmiar ograniczony.
- **Limit na IP sprawdzany przed wspólnym:** zablokowany klient nie zużywa wspólnej puli, a dzienny limit na IP ogranicza jedną osobę do dziesiątej części puli.
- **Model `openai/gpt-oss-120b`:** ma w Groq status produkcyjny (modele Preview mogą zniknąć z krótkim wyprzedzeniem) i w próbie ośmiu pytań po polsku nie wymyślał cen ani usług. Zdarza mu się pominąć pozycję przy pytaniu o kilka zabiegów naraz.
- **Model zapasowy:** gdy główny zwróci błąd (np. limit minutowy), serwer od razu pyta `openai/gpt-oss-20b` zamiast czekać. Groq liczy limity osobno dla każdego modelu. Zły klucz API nie uruchamia zapasu. Oba modele muszą obsługiwać to samo `GROQ_REASONING_EFFORT`.
- **Jedno źródło danych:** ceny, FAQ i telefon leżą w `backend/data/` i korzystają z nich strona oraz czat. Brak ceny dla karty zabiegu przerywa build.

## Ograniczenia

- Darmowy plan Groq daje 100 zapytań na dobę i 8000 tokenów na minutę, dlatego wspólny limit to `100/day`. Przy większym ruchu potrzebny jest płatny plan.
- Liczniki limitów są w pamięci procesu. Restart je zeruje, a przy kilku workerach każdy liczy osobno. Rozwiązaniem byłby Redis.
- Darmowa usługa na Render zasypia po 15 minutach bez ruchu, pierwsze wejście trwa potem około minuty, a liczniki limitów się zerują.
- Na Render serwer ufa nagłówkowi `X-Forwarded-For` od każdego (`--forwarded-allow-ips='*'`), więc limit na IP da się obejść podrobionym adresem. Wspólny limit dzienny nadal działa.
- Za reverse proxy trzeba wskazać jego adres, inaczej wszyscy klienci będą mieli to samo IP:
  ```bash
  uv run uvicorn backend.main:app --forwarded-allow-ips="ADRES_PROXY"
  ```
- Baza wiedzy jest wczytywana raz przy starcie, więc po zmianie plików w `backend/data/` trzeba zrestartować serwer.
- Wielu klientów sieci komórkowej może dzielić jeden adres IP, a więc i limit.
- Polityka prywatności (`/polityka-prywatnosci/`) to szkic, który wymaga akceptacji właścicielki.
- Model może się pomylić. Instrukcje ograniczają go do bazy wiedzy, ale tego nie gwarantują.
