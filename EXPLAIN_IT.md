# Explain the prototype

JONs sense antenna movement. aBN1 participates in the antennal grooming pathway. Input here is artificial neural stimulation rate, not a calibrated physical antenna displacement. Output is aBN1 spikes per second, not grooming behavior.

A connection count supplies structure; the assumed common synaptic gain and neuron dynamics supply a functional model. At rest with zero drive, voltage remains -52 mV. A synaptic event with ten signed excitatory contacts adds 2.75 mV to g, not immediately to voltage. g then decays and drives voltage through the membrane equation.

Glossary: connectome = structural wiring; LIF = leaky integrate-and-fire; ablation = removal of a modeled component; refractory = temporary inability to spike.

Questions: Is this whole-brain? No, an induced subgraph. Is output behavior? No, neural firing. Are weights measured strengths? Counts are structural, gain is assumed. Does it reproduce the paper? Not yet. Why omit robot? No justified mapping from this output to duck walking.

Exercises: change input rate; remove connections; halve gain. Predict the result before running each control. Personally inspect run.py and the source equations before presenting this work.
