import sys
import types
import unittest


# reader.py imports ppadb at module import time, but this unit test exercises
# only its retry logic and should not require a running ADB server.
ppadb = types.ModuleType("ppadb")
ppadb_client = types.ModuleType("ppadb.client")
ppadb_client.Client = object
sys.modules.setdefault("ppadb", ppadb)
sys.modules.setdefault("ppadb.client", ppadb_client)
sys.modules.setdefault("numpy", types.ModuleType("numpy"))

from oculus_reader.reader import OculusReader


class FakeClient:
    def __init__(self):
        self.device_calls = 0

    def remote_connect(self, ip_address, port):
        return None

    def device(self, serial):
        self.device_calls += 1
        if self.device_calls == 1:
            return None
        return serial


class NetworkDeviceRetryTest(unittest.TestCase):
    def test_returns_device_found_by_recursive_retry(self):
        reader = OculusReader.__new__(OculusReader)
        reader.ip_address = "192.0.2.10"
        reader.port = 5555

        device = reader.get_network_device(FakeClient())

        self.assertEqual(device, "192.0.2.10:5555")


if __name__ == "__main__":
    unittest.main()
