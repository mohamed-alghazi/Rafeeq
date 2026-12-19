# Rafeeq

Rafeeq helps people check fees and follow up on applications in Madar, a fictional municipality. It works in Arabic and English.

I built it as an individual project for [SDAIA Academy’s Advanced Agentic AI Systems Engineering course](https://github.com/SDAIAAcademy/agentic-ai).

![Rafeeq desktop portal with Arabic navigation and language switch](docs/images/rafeeq-portal.png)

[Mobile view](docs/images/rafeeq-mobile.png)

## How it works

Ask “How much does a 3 m² illuminated sign cost?” The AI assistant checks the policy and calculates the fee of **750 SAR**. You can also use the calculator directly.

To track an application, verify it with the sample details. You can then book an inspection or request a refund. Nothing changes until you confirm. No real money is involved.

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
