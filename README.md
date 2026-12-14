# Polymarket Automation Lab

Open-source tools for Polymarket market monitoring, trading research, and automated strategy backtesting.

## First version
Read-only public market monitor. It does not place orders or connect to a wallet.

## Run
Requires Python 3.10+.

```bash
python -m pip install -r requirements.txt
python app.py
```

## Safety
No wallet keys or secrets are needed. Never commit credentials to GitHub. Market data may be delayed or incomplete; this tool is not a trading recommendation.
