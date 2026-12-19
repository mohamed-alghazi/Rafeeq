# Rafeeq

Rafeeq helps people check municipal applications, calculate permit fees and manage inspection appointments in Arabic. I built it as an individual project for [SDAIA Academy’s Advanced Agentic AI Systems Engineering course](https://github.com/SDAIAAcademy/agentic-ai).

![Rafeeq service portal](docs/images/rafeeq-portal.png)

## How it works

- Calculate fees and search the five local policy documents without signing in. A 3 m² illuminated sign costs 750 SAR under POL-02.
- Select **ابدأ الخدمة** to check an application, book or change an inspection, request a refund or escalate a delay.
- Use **تعبئة بيانات التجربة** in the verification form to fill in the sample details. Review each proposed action before approving or rejecting it.

Madar is fictional. Use synthetic data only. The app records actions in SQLite and never transfers money. Refunds over 1,000 SAR also require finance review.

## Run locally

Install Python 3.11+ and uv.

```bash
git clone https://github.com/mohamed-alghazi/Rafeeq.git
cd Rafeeq
uv sync --frozen
uv run uvicorn rafeeq.api:app --host 127.0.0.1 --port 8000
```

Open the address printed in the terminal. Direct services work without an API key. For optional Arabic or English chat, copy `.env.example` to `.env`, set `OPENROUTER_API_KEY` and restart the server. Keep the key private.

## Tests

```bash
uv run pytest
```

The [local search benchmark](evaluations/retrieval/results/REPORT.md) measures policy retrieval. The [assistant evaluation](results/README.md) tracks live model testing separately.

## Built with

Python · FastAPI · SQLite · scikit-learn · MCP · OpenRouter

[User guide](docs/USER_GUIDE.md) · [Technical notes](docs/TECHNICAL.md) · [Security](docs/SECURITY.md) · [Data credits](data/ATTRIBUTION.md)

Thanks to SDAIA Academy and [Dr. Modar M. Alfadly](https://github.com/xmodar) for their guidance.
