"""Educational toy model for symbolic biological sequence information.

This module is not a biochemical simulator. It does not model molecular
dynamics, enzymes, replication machinery, cells, or abiogenesis.
"""

from __future__ import annotations

import random

DNA_BASES = frozenset("ATGC")
DNA_TO_RNA = str.maketrans({"A": "U", "T": "A", "G": "C", "C": "G"})
DNA_COMPLEMENT = str.maketrans({"A": "T", "T": "A", "G": "C", "C": "G"})


def validate_dna(sequence: str) -> str:
    """Return an uppercase DNA sequence or raise ValueError."""
    normalized = sequence.strip().upper()
    if not normalized:
        raise ValueError("DNA sequence must not be empty.")
    invalid = set(normalized) - DNA_BASES
    if invalid:
        raise ValueError(f"Invalid DNA symbols: {''.join(sorted(invalid))}")
    return normalized


def complementary_strand(sequence: str) -> str:
    """Return the complementary DNA strand in aligned 5'->3' display order.

    This is a symbolic base-complement operation. Real DNA strands are
    antiparallel; this function does not draw their physical orientation.
    """
    dna = validate_dna(sequence)
    return dna.translate(DNA_COMPLEMENT)


def transcribe_template(sequence: str) -> str:
    """Return a simplified RNA complement of the supplied DNA template."""
    dna = validate_dna(sequence)
    return dna.translate(DNA_TO_RNA)


def gc_fraction(sequence: str) -> float:
    """Return the fraction of bases that are G or C."""
    dna = validate_dna(sequence)
    return sum(base in "GC" for base in dna) / len(dna)


def mutate(sequence: str, mutation_probability: float, seed: int | None = None) -> str:
    """Apply independent point substitutions with the given per-base probability."""
    dna = validate_dna(sequence)
    if not 0.0 <= mutation_probability <= 1.0:
        raise ValueError("mutation_probability must be between 0 and 1.")

    rng = random.Random(seed)
    mutated: list[str] = []
    for base in dna:
        if rng.random() < mutation_probability:
            alternatives = sorted(DNA_BASES - {base})
            mutated.append(rng.choice(alternatives))
        else:
            mutated.append(base)
    return "".join(mutated)


def main() -> None:
    template = "ATGCCGTTAAGC"
    print("PROJECT ABYSS — Day 001 sequence-information toy model")
    print(f"DNA template:       {template}")
    print(f"Complement:         {complementary_strand(template)}")
    print(f"RNA transcript:     {transcribe_template(template)}")
    print(f"GC fraction:        {gc_fraction(template):.3f}")
    print(f"Example mutation:   {mutate(template, 0.15, seed=7)}")
    print("\nReminder: symbolic educational model, not a biochemical simulation.")


if __name__ == "__main__":
    main()
