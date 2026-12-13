import unittest

from computational_neuroscience.day_001_neural_network_evolution.network_propagation import (
    make_chain,
    make_ring,
    make_star,
    signal_steps,
)


class NetworkPropagationTests(unittest.TestCase):
    def test_chain_distance(self):
        self.assertEqual(max(signal_steps(make_chain(10), 0).values()), 9)

    def test_star_center_reaches_all_in_one_step(self):
        distances = signal_steps(make_star(10), 0)
        self.assertEqual(len(distances), 10)
        self.assertEqual(max(distances.values()), 1)

    def test_ring_distance(self):
        distances = signal_steps(make_ring(10), 0)
        self.assertEqual(len(distances), 10)
        self.assertEqual(max(distances.values()), 5)

    def test_invalid_ring_size(self):
        with self.assertRaises(ValueError):
            make_ring(2)

    def test_invalid_start(self):
        with self.assertRaises(ValueError):
            signal_steps(make_chain(4), 9)


if __name__ == "__main__":
    unittest.main()
