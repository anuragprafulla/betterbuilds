"""Run: python3 -m unittest test_devices (from this folder)."""
import unittest
from devices import pick


def dev(name, udid, pairing="paired", tunnel="disconnected", transport="localNetwork", platform="iOS", reality="physical"):
    return {"identifier": "CORE-" + udid, "deviceProperties": {"name": name},
            "hardwareProperties": {"udid": udid, "platform": platform, "deviceType": "iPhone", "reality": reality},
            "connectionProperties": {"pairingState": pairing, "tunnelState": tunnel, "transportType": transport}}


def doc(*ds):
    return {"info": {"jsonVersion": 2}, "result": {"devices": list(ds)}}


class Pick(unittest.TestCase):
    def test_none(self):
        self.assertEqual(pick({}), "")
        self.assertEqual(pick(doc()), "")

    def test_skips_unpaired_unavailable_and_other_platforms(self):
        self.assertEqual(pick(doc(dev("A", "1", pairing="unpaired"), dev("B", "2", tunnel="unavailable"),
                                  dev("Watch", "3", platform="watchOS"), dev("Sim", "4", reality="virtual"))), "")

    def test_wireless_paired_counts(self):
        self.assertEqual(pick(doc(dev("Phone", "00008110-AAA"))), "00008110-AAA")

    def test_prefers_connected_then_wired(self):
        d = doc(dev("Old", "1"), dev("Cable", "2", transport="wired"), dev("Live", "3", tunnel="connected"))
        self.assertEqual(pick(d), "3")

    def test_by_name_or_udid(self):
        d = doc(dev("Prafulla's iPhone", "1"), dev("Test iPhone", "2"))
        self.assertEqual(pick(d, "Test iPhone"), "2")
        self.assertEqual(pick(d, "1"), "1")
        self.assertEqual(pick(d, "nope"), "")


if __name__ == "__main__":
    unittest.main()
