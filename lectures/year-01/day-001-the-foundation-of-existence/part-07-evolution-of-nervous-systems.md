# DAY 001 — Lecture 001, Part 7
## Evolution of Nervous Systems: From Cellular Signalling to Neural Networks

**Status:** CREATED — scientific review and learner assessment pending  
**Scope:** Educational synthesis; not a claim that the origin of neurons is settled.

## Learning objectives

By the end, the learner should be able to:
1. Distinguish cellular signalling, electrical excitability, neural signalling, and neural networks.
2. Explain why the absence of neurons does not mean the absence of biological coordination.
3. Compare major early-diverging animal lineages without treating living species as direct ancestors.
4. Describe nerve nets, ganglia, nerve cords, and centralization.
5. Explain why the origin of neurons remains an active evolutionary question.
6. Build and test a simple abstract network-propagation model, while stating why it is not a biological neuron simulation.

## 1. Communication before neurons

Cells can detect environmental conditions through receptors and transduction pathways. A simplified chain is:

External stimulus → receptor → intracellular signalling → cellular response.

Chemical signalling, membrane excitability, cell-to-cell communication, and neural signalling are related but not interchangeable concepts. Signalling pathways and excitable membranes are widespread biological mechanisms; a conventional neuron is a specialized cell type with particular structural and functional properties.

## 2. Comparative animal biology

- **Porifera (sponges):** no conventional neurons or nervous system; nevertheless, cells coordinate physiological activities.
- **Placozoa:** simple multicellular animals without conventional neurons; useful for studying coordination in the absence of a nervous system.
- **Ctenophora (comb jellies):** possess neural systems with distinctive molecular and structural features.
- **Cnidaria:** include hydra, jellyfish, and corals; many have diffuse nerve nets rather than a vertebrate-like centralized brain.
- **Bilateria:** include worms, insects, molluscs, and vertebrates; nervous-system architectures vary widely and may include ganglia, nerve cords, and centralized brains.

This is a comparison of living lineages, not a ladder of progress. Living sponges are not the ancestors of living vertebrates; all extant groups have their own evolutionary histories.

## 3. The origin-of-neurons debate

Three broad classes of hypotheses are discussed:

1. **Single origin with subsequent losses:** neurons arose in an early animal ancestor and were later lost in some lineages.
2. **Independent origins:** neural systems arose independently in different animal lineages.
3. **Mosaic or mixed histories:** some molecular modules may be ancient and shared, while cell types, synapses, or network architectures diversified or arose independently.

The exact branching order near the base of the animal tree and the homology of particular neural features remain debated. Do not present any one scenario as settled fact.

## 4. Molecular modules

Research examines the evolutionary history of:
- ion channels and membrane excitability;
- calcium signalling;
- regulated secretion and vesicle machinery;
- receptors and intracellular signalling pathways;
- cell-adhesion and synaptic scaffolding proteins.

The presence of an ancient molecular component does not by itself prove that an ancestral animal possessed a modern neuron or synapse. Function, cell-type context, developmental expression, and phylogenetic distribution must also be investigated.

## 5. Neural architectures

- **Nerve net:** distributed neuronal network without a single vertebrate-like central brain.
- **Ganglion:** a cluster of neuronal cell bodies and connections.
- **Nerve cord:** longitudinal neural structure.
- **Cephalization:** concentration of sensory and neural structures toward the anterior end.
- **Central nervous system:** in vertebrates, principally brain and spinal cord.

Evolution is not a single linear progression from simple to complex. Different lineages evolved architectures suited to their body plans, ecological niches, and histories.

## 6. Why centralization can be useful

A centralized structure can integrate signals from multiple sensory systems, coordinate distant effectors, and support flexible action selection. This is not a single-purpose explanation for brain evolution: body plan, locomotion, sensory ecology, development, and historical contingency also matter.

## 7. Mathematical abstraction

Represent a network as a graph G = (V, E), where V is a set of nodes and E is a set of connections. A shortest-path model can compare how a signal might reach nodes under different topologies.

This abstraction ignores membrane potentials, synaptic weights, firing thresholds, inhibition, conduction delays, neuromodulation, and plasticity. It is a graph-theory exercise, not a mechanistic neural simulation.

## 8. Practical

Run `computational-neuroscience/day-001_neural_network_evolution/network_propagation.py` and its tests. Compare chain, star, and ring graphs. Record:
- number of reachable nodes;
- maximum shortest-path distance from the source;
- assumptions and limitations;
- why shortest-path distance is not equivalent to biological conduction time.

## Research questions

1. Which molecular modules predate neurons?
2. Which evidence distinguishes homology from convergence?
3. How should neural-like secretory cells be classified?
4. What comparative data are missing from early-diverging animal lineages?
5. How do network topology and endogenous activity interact?

## Research standards

Separate established observations, interpretations, hypotheses, and speculation. A simulation is not a biological measurement. A passing software test verifies code behavior, not an evolutionary hypothesis.

## Selected literature

- Sachkova, M., Modepalli, V., & Kittelmann, M. (2025). *The Deep Evolutionary Roots of the Nervous System*. Annual Review of Neuroscience. https://doi.org/10.1146/annurev-neuro-112723-040945
- Sachkova, M. (2024). *Evolutionary origin of the nervous system from Ctenophora prospective*. Evolution & Development. https://doi.org/10.1111/ede.12472
- Kennedy & Weissbourd (2024). *Dynamics of neural activity in early nervous system evolution*. https://pmc.ncbi.nlm.nih.gov/articles/PMC11694645/
- Sheloukhova, L. & Watanabe, H. (2024). *Evolution of glial cells: a non-bilaterian perspective*. https://doi.org/10.1186/s13064-024-00184-4
- *Ancient gene linkages support ctenophores as sister to other animals* (2023). Nature. https://doi.org/10.1038/s41586-023-05936-6
- Colgren, J. J. & Burkhardt, P. (2025; journal volume 2026). *The evolutionary origins of synaptic proteins and their changing roles in different organisms across evolution*. Nature Reviews Neuroscience. https://doi.org/10.1038/s41583-025-00983-6
