import unittest

from computational_neuroscience.day_001_sequence_information.sequence_information import (
    complementary_strand,
    gc_fraction,
    mutate,
    transcribe_template,
    validate_dna,
)


class SequenceInformationTests(unittest.TestCase):
    def test_validation_normalizes_case_and_whitespace(self):
        self.assertEqual(validate_dna(" atgc "), "ATGC")

    def test_validation_rejects_invalid_symbols(self):
        with self.assertRaises(ValueError):
            validate_dna("ATGX")

    def test_validation_rejects_empty_sequence(self):
        with self.assertRaises(ValueError):
            validate_dna("  ")

    def test_complement(self):
        self.assertEqual(complementary_strand("ATGC"), "TACG")

    def test_transcription_template_mapping(self):
        self.assertEqual(transcribe_template("ATGC"), "UACG")

    def test_gc_fraction(self):
        self.assertAlmostEqual(gc_fraction("GGCCAT"), 4 / 6)

    def test_mutation_is_reproducible_with_seed(self):
        first = mutate("ATGCATGC", 0.5, seed=12)
        second = mutate("ATGCATGC", 0.5, seed=12)
        self.assertEqual(first, second)

    def test_zero_mutation_probability_preserves_sequence(self):
        self.assertEqual(mutate("ATGC", 0.0, seed=1), "ATGC")

    def test_full_mutation_probability_changes_each_base(self):
        original = "ATGC"
        changed = mutate(original, 1.0, seed=2)
        self.assertEqual(len(changed), len(original))
        self.assertTrue(all(a != b for a, b in zip(original, changed)))


if __name__ == "__main__":
    unittest.main()
