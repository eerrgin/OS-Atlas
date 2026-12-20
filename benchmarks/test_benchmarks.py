import importlib.util, tempfile, unittest
from pathlib import Path
P = Path(__file__).with_name("run_benchmarks.py")
S = importlib.util.spec_from_file_location("os_atlas_benchmarks", P)
M = importlib.util.module_from_spec(S)
S.loader.exec_module(M)

class BenchmarkTests(unittest.TestCase):
    def test_prime_count(self):
        self.assertEqual(M.cpu_work(10), 4)
    def test_cpu_repeats(self):
        result = M.measure_cpu(100, 2)
        self.assertEqual(result["prime_count"], 25)
        self.assertEqual(len(result["seconds"]), 2)
    def test_disk_temp_file_is_removed(self):
        with tempfile.TemporaryDirectory() as folder:
            result = M.measure_disk(Path(folder), 1, 64)
            self.assertEqual(result["bytes"], 1048576)
            self.assertEqual(list(Path(folder).iterdir()), [])
    def test_memory_schema(self):
        result = M.memory_bytes()
        self.assertTrue({"total_bytes", "available_bytes", "source"} <= set(result))

if __name__ == "__main__":
    unittest.main()
