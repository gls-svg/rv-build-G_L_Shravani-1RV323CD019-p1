import unittest

from app import app, shipment_decisions


class DeliveryDecisionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shipments = {row["shipment_id"]: row for row in shipment_decisions()}

    def test_sf2001_returns_after_four_failures(self):
        shipment = self.shipments["SF2001"]
        self.assertEqual(shipment["decision"], "RETURN_TO_SELLER")
        self.assertEqual(shipment["attempts"], 4)
        self.assertIn("4 of 4 total", shipment["reason"])

    def test_sf2002_escalates_failure_after_delivery(self):
        shipment = self.shipments["SF2002"]
        self.assertEqual(shipment["decision"], "ESCALATE_TO_SUPPORT")
        self.assertIn("follows a recorded delivery", shipment["reason"])

    def test_sf2004_normalizes_outcome_and_retries(self):
        shipment = self.shipments["SF2004"]
        self.assertEqual(shipment["outcome"], "CUSTOMER_UNREACHABLE")
        self.assertEqual(shipment["decision"], "RETRY_TOMORROW")

    def test_sf2005_keeps_blank_hub_and_can_be_filtered(self):
        shipment = self.shipments["SF2005"]
        self.assertEqual(shipment["hub"], "UNKNOWN")
        self.assertEqual(shipment["decision"], "ESCALATE_TO_SUPPORT")
        response = app.test_client().get("/", query_string={"hub": "UNKNOWN"})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"SF2005", response.data)
        self.assertNotIn(b"SF2002", response.data)

    def test_sf1001_counts_exact_duplicates_once(self):
        shipment = self.shipments["SF1001"]
        self.assertEqual(shipment["attempts"], 1)
        self.assertEqual(shipment["decision"], "RETRY_TOMORROW")

    def test_sf1017_escalates_latest_damage_after_refusals(self):
        shipment = self.shipments["SF1017"]
        self.assertEqual(shipment["outcome"], "DAMAGED")
        self.assertEqual(shipment["attempts"], 3)
        self.assertEqual(shipment["decision"], "ESCALATE_TO_SUPPORT")

    def test_sf1022_uses_timestamp_and_hides_delivered_shipment(self):
        shipment = self.shipments["SF1022"]
        self.assertEqual(shipment["outcome"], "DELIVERED")
        self.assertIsNone(shipment["decision"])
        response = app.test_client().get("/")
        self.assertEqual(response.status_code, 200)
        self.assertNotIn(b"SF1022", response.data)


if __name__ == "__main__":
    unittest.main()
