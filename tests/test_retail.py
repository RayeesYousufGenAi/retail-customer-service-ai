import unittest

from retail_ai.policy import OrderContext, decide_refund_policy


class TestRetailPolicy(unittest.TestCase):
    def test_damaged_item_overrides_final_sale_and_flags_high_value_approval(self):
        res = decide_refund_policy(OrderContext("ORD-1", 10, True, True, 320.0))
        self.assertTrue(res["eligible"])
        self.assertEqual(res["action"], "full_refund_or_replacement")
        self.assertTrue(res["requires_approval"])

    def test_expired_return_window_denies_auto_refund(self):
        res = decide_refund_policy(OrderContext("ORD-2", 45, False, False, 50.0))
        self.assertFalse(res["eligible"])


if __name__ == "__main__":
    unittest.main()
