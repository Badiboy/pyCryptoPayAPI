import unittest
from unittest.mock import Mock, patch

from pyCryptoPayAPI import Invoice, pyCryptoPayAPI


class InvoiceSwapTests(unittest.TestCase):
    def test_create_invoice_forwards_swap_exclusions(self):
        client = pyCryptoPayAPI("token", result_as_class=True)
        response = Mock()
        response.json.return_value = {
            "ok": True,
            "result": {"invoice_id": 1, "swap_excluded_assets": "USDT,TON"},
        }

        with patch("pyCryptoPayAPI.api.requests.get", return_value=response) as get:
            invoice = client.create_invoice(
                asset="USDT", amount="1", swap_to="BTC", swap_excluded_assets="USDT,TON"
            )
            params = get.call_args.kwargs["params"]
            self.assertEqual("BTC", params["swap_to"])
            self.assertEqual("USDT,TON", params["swap_excluded_assets"])
            self.assertEqual("USDT,TON", invoice.swap_excluded_assets)

            client.create_invoice(asset="USDT", amount="1", swap_to="BTC")
            self.assertNotIn("swap_excluded_assets", get.call_args.kwargs["params"])

    def test_existing_invoice_payload_defaults_swap_exclusions_to_none(self):
        self.assertIsNone(getattr(Invoice({"invoice_id": 1}), "swap_excluded_assets", "missing"))
