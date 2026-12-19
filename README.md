# Rafeeq

Rafeeq is an AI assistant for Madar, a fictional city. It helps people check permit fees, track applications and book inspections in Arabic or English.

I built it as an individual project for [SDAIA Academy’s Advanced Agentic AI Systems Engineering course](https://github.com/SDAIAAcademy/agentic-ai).

![Rafeeq desktop portal in English](docs/images/rafeeq-portal-fees-en.png)

[Mobile view](docs/images/rafeeq-mobile-fees-en.png)

## How it works

Rafeeq looks up city rules and uses the same fee calculator as the web app. A permit for a 3 m² illuminated sign costs **750 SAR** under policy POL-02.

Sample applicants can check their application status, book inspections and request refunds. Each change requires confirmation. No real payments are made.

## Tests

```bash
uv run pytest
```

In the [policy search test](evaluations/retrieval/results/REPORT.md), the best search method found the right policy first for 24 of 26 questions. [Chat evaluation](results/README.md) is still pending.

[User guide](docs/USER_GUIDE.md) · [Technical notes](docs/TECHNICAL.md) · [Security](docs/SECURITY.md) · [Data credits](data/ATTRIBUTION.md)

Thanks to SDAIA Academy and [Dr. Modar M. Alfadly](https://github.com/xmodar) for their guidance.
