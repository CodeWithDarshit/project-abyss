# Research Notebook — DAY 001, Part 7

**Experiment ID:** ABYSS-EVO-001  
**Topic:** Evolution of nervous systems  
**Status:** CREATED; learner observations and assessment pending

## Research question
How does abstract network topology affect shortest-path signal propagation?

## Hypothesis
For the same number of nodes and source at node 0, the star graph will have a smaller maximum shortest-path distance than the chain graph. The ring graph will provide two directions around the cycle.

## Model
Unweighted undirected graphs; breadth-first search computes shortest-path distances.

## Procedure
1. Run the practical script.
2. Run the automated tests.
3. Record the reachable node count and maximum shortest-path distance.
4. Explain why this graph abstraction is not a biophysical neuron model.

## Results
_To be completed after the learner runs the experiment._

## Limitations
The model excludes neuronal membrane dynamics, synaptic transmission, delays, weights, firing thresholds, inhibition, plasticity, and biological noise.

## Interpretation
_To be completed after observing results. Do not infer real evolutionary history from this toy model._

## Next research questions
- How would weighted edges change propagation?
- How would conduction delays affect arrival time?
- How could a simple thresholded dynamical model differ from shortest-path propagation?
