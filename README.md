# Rafeeq

Rafeeq is an AI assistant for Madar, a fictional city. It helps residents manage permits and inspections.

I built it as an individual project for [SDAIA Academy’s Advanced Agentic AI Systems Engineering course](https://github.com/SDAIAAcademy/agentic-ai).

![Rafeeq desktop portal in English](docs/images/rafeeq-portal-fees-en.png)

## How it works

- **AI assistant** answers questions in Arabic and English using Madar’s policies.
- **Permit fees** are calculated from the permit type and size.
- **Applications** let verified users check status, book inspections and request refunds. Changes require confirmation.

## Policy search accuracy

Adding character matching to word search improved [top-1 accuracy](evaluations/retrieval/results/REPORT.md) from **88.5% (23/26)** to **92.3% (24/26)** on the same 26 questions. This measures policy selection only.

Thanks to SDAIA Academy and [Dr. Modar M. Alfadly](https://github.com/xmodar) for their guidance.
