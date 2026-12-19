# Rafeeq

Rafeeq helps people check fees and follow up on applications in Madar, a fictional municipality. It works in Arabic and English.

I built it as an individual project for [SDAIA Academy’s Advanced Agentic AI Systems Engineering course](https://github.com/SDAIAAcademy/agentic-ai).

![Rafeeq desktop portal in English](docs/images/rafeeq-portal-en.png)

[Mobile view](docs/images/rafeeq-mobile-en.png)

## How it works

Select **Choose a service** to check an application, book an inspection or request a refund. Use the sample details to verify your identity. You can review each request before you confirm it.

For a quick fee estimate, open **Fee calculator** or ask the AI assistant in **Chat**. For example, a permit for a 3 m² illuminated sign costs **750 SAR**.

## Run locally

Install Python 3.11+ and uv.

```bash
git clone https://github.com/mohamed-alghazi/Rafeeq.git
cd Rafeeq
uv sync --frozen
uv run uvicorn rafeeq.api:app --host 127.0.0.1 --port 8000
```

Open the address printed in the terminal. Only chat needs an API key. To enable it, copy `.env.example` to `.env`, set `OPENROUTER_API_KEY` and restart the server. Keep the key private.

## Tests

```bash
uv run pytest
```

In the [policy search test](evaluations/retrieval/results/REPORT.md), the best search method found the right policy first for 24 of 26 questions. [Chat evaluation](results/README.md) is still pending.

[User guide](docs/USER_GUIDE.md) · [Technical notes](docs/TECHNICAL.md) · [Security](docs/SECURITY.md) · [Data credits](data/ATTRIBUTION.md)

Thanks to SDAIA Academy and [Dr. Modar M. Alfadly](https://github.com/xmodar) for their guidance.
