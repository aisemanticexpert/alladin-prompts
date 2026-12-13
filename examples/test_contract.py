import unittest
from contract import validate_invoice, validate_policy_answer

class ContractTests(unittest.TestCase):
    def test_normal_invoice(self):
        source = "Invoice 38; Subtotal 12.00; Tax 2.40; Total EUR 14.40"
        value = {"number":"38", "total":"14.40", "currency":"EUR",
                 "evidence":{"number":"Invoice 38", "total":"Total EUR 14.40", "currency":"EUR"},
                 "review":False}
        self.assertEqual(validate_invoice(value, source)["total"], "14.40")

    def test_missing_currency_is_not_defaulted(self):
        source = "Invoice 39; Total 12.00"
        value = {"number":"39", "total":"12.00", "currency":None,
                 "evidence":{"number":"Invoice 39", "total":"Total 12.00"}, "review":True}
        self.assertIsNone(validate_invoice(value, source)["currency"])

    def test_unsupported_span_is_rejected(self):
        value = {"number":"38", "total":"14.40", "currency":"EUR",
                 "evidence":{"number":"Invoice 38", "total":"Total EUR 14.40", "currency":"EUR"},
                 "review":False}
        with self.assertRaises(ValueError): validate_invoice(value, "Invoice 38; Total USD 14.40")

    def test_invented_citation_is_rejected(self):
        value={"reply":"Fourteen days", "evidence":["R-99"], "status":"answerable", "missing_inputs":[]}
        with self.assertRaises(ValueError): validate_policy_answer(value,{"R-14 §2.1"})

if __name__ == "__main__": unittest.main()
