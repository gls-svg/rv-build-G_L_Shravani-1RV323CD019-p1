# P1: Failed Delivery Triage

This Flask app reads `p1_delivery_attempts.csv` and shows the next action and reason for each undelivered shipment. Choose a hub to filter the table, decision counts, and hidden-delivery count.

## Run locally

From the project folder, run these commands in order.

```sh
pip install -r requirements.txt
python app.py
```

Open [http://127.0.0.1:5001](http://127.0.0.1:5001/).

## Run tests

```sh
python -m unittest -v
```

See [ASSUMPTIONS.md](ASSUMPTIONS.md) for the decision rules and examples.
