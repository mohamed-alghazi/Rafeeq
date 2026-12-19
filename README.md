# Rafeeq

Rafeeq helps people check fees and follow up on applications in Madar, a fictional municipality. It works in Arabic and English.

I built it as an individual project for [SDAIA Academy’s Advanced Agentic AI Systems Engineering course](https://github.com/SDAIAAcademy/agentic-ai).

![Rafeeq desktop portal in English](docs/images/rafeeq-portal-en.png)

[Mobile view](docs/images/rafeeq-mobile-en.png)

## How it works

The AI assistant looks up municipal policies and uses the same fee calculator as the web app. A permit for a 3 m² illuminated sign costs **750 SAR** under policy POL-02.

Sample applicants can check their application status, book inspections and request refunds. Each change requires confirmation. No real payments are made.

## Run locally

Python 3.11+ · uv

```bash
git clone https://github.com/mohamed-alghazi/Rafeeq.git
cd Rafeeq
uv sync --frozen
uv run uvicorn rafeeq.api:app --host 127.0.0.1 --port 8000
```

Optional environment variables · `OPENROUTER_API_KEY` (chat)

## Tests

```bash
uv run pytest
```

In the [policy search test](evaluations/retrieval/results/REPORT.md), the best search method found the right policy first for 24 of 26 questions. [Chat evaluation](results/README.md) is still pending.

[User guide](docs/USER_GUIDE.md) · [Technical notes](docs/TECHNICAL.md) · [Security](docs/SECURITY.md) · [Data credits](data/ATTRIBUTION.md)

Thanks to SDAIA Academy and [Dr. Modar M. Alfadly](https://github.com/xmodar) for their guidance.
