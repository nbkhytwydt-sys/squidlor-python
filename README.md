# squidlor-python
Typed Python client for the Squidlor REST API.

## Install
pip install squidlor

## Quickstart
from squidlor import SquidlorClient
client = SquidlorClient(api_key="sq_live_...")
print(client.get_price("BTC/USD"))
print(client.list_feeds())
