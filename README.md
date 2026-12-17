# Odnowa – strona salonu urody z czatem AI

[![CI](https://github.com/MateuszRuszczynski/salon-odnowa/actions/workflows/ci.yml/badge.svg)](https://github.com/MateuszRuszczynski/salon-odnowa/actions/workflows/ci.yml)

Strona salonu urody Odnowa w Pieniężnie z cennikiem, galerią efektów i asystentem, który odpowiada na pytania o zabiegi, ceny i pielęgnację na podstawie bazy wiedzy salonu.

## Stack

- **Backend:** Python 3.14, FastAPI, Pydantic, Groq API, slowapi
- **Frontend:** Astro, Tailwind CSS, Motion, TypeScript
- **Jakość:** pytest, ruff, mypy, pre-commit, GitHub Actions
- **Zależności:** uv, npm

## Jak to działa

```mermaid
flowchart LR
    B[Przeglądarka] -->|strona statyczna| F[FastAPI]
    B -->|POST /api/chat + historia| F
    K[(knowledge.md, pricing.json, faq.json)] --> F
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

## Konfiguracja

| Zmienna | Domyślnie | Znaczenie |
|---|---|---|
| `GROQ_API_KEY` | brak | klucz API Groq |
| `GROQ_MODEL` | `qwen/qwen3.8-27b` | model odpowiadający na czacie |
| `CHAT_RATE_LIMIT` | `10/minute` | limit zapytań z jednego adresu IP |
| `CHAT_DAILY_LIMIT` | `500/day` | wspólny limit dla wszystkich |
| `ALLOWED_ORIGINS` | `http://localhost:4321,http://127.0.0.1:8000` | domeny, które mogą wywoływać API z przeglądarki |

Ustawienia czyta `backend/config.py` (pydantic-settings): ze zmiennych środowiskowych, a potem z pliku `.env`. Tam też można zmienić `GROQ_MAX_TOKENS`, `GROQ_TEMPERATURE`, `GROQ_TIMEOUT_SECONDS` i `GROQ_MAX_RETRIES`.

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
| 422 | niepoprawna lub za długa historia rozmowy |
| 429 | przekroczony limit zapytań |
| 503 | model jest niedostępny albo brakuje klucza |

Limity historii: 10 wiadomości, 12 000 znaków łącznie, 1000 znaków na pytanie. Interaktywna dokumentacja: http://127.0.0.1:8000/docs.

## Testy

```bash
uv run pytest
uv run ruff check .
uv run mypy backend tests
uv run pre-commit install
```

Testy nie łączą się z Groq: odpowiedzi modelu udaje `httpx.MockTransport`. Te same sprawdzenia i build strony uruchamiają się w GitHub Actions.

## Decyzje projektowe

- **Backend zamiast wywołań z przeglądarki:** klucz API zostaje na serwerze, a limity da się wyegzekwować.
- **Cała baza wiedzy w prompcie, bez wyszukiwania (RAG):** baza mieści się w jednym krótkim pliku, więc indeks i embeddingi byłyby zbędną złożonością.
- **Historia rozmowy po stronie przeglądarki:** serwer nie przechowuje rozmów i nie potrzebuje bazy danych. Historię można sfałszować, dlatego rola `system` jest odrzucana, a rozmiar ograniczony.
- **Limit na IP sprawdzany przed dziennym:** zablokowany klient nie zużywa wspólnej puli.

## Ograniczenia

- Liczniki limitów są w pamięci procesu. Restart je zeruje, a przy kilku workerach każdy liczy osobno. Rozwiązaniem byłby Redis.
- Za reverse proxy trzeba wskazać jego adres, inaczej wszyscy klienci będą mieli to samo IP:
  ```bash
  uv run uvicorn backend.main:app --forwarded-allow-ips="ADRES_PROXY"
  ```
- Cennik i FAQ są w `backend/data/pricing.json` i `faq.json`, wspólnych dla strony i czata. Ceny na kartach zabiegów (`web/src/data/site.ts`, `Hero.astro`) są jeszcze wpisane osobno.
- Model może się pomylić. Instrukcje ograniczają go do bazy wiedzy, ale tego nie gwarantują.
