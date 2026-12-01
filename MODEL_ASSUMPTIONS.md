# Model

Voltage: dv/dt=(-52-v+g)/20, with mV and ms. Synaptic drive: dg/dt=-g/5. A spike above -45 mV resets voltage to -52 and g to zero, followed by 2.2 ms refractory. Delayed synaptic increment is 0.275 mV times the signed connection count, after 1.8 ms. Exact subthreshold integration; discrete threshold timing. Input neurons receive Bernoulli events per time step (approximate Poisson) and a 68.75 mV voltage increment, with zero refractory.

These parameters follow author model.py, but the network is restricted to JON CE/F plus aBN1. Outside inputs and outputs are omitted; no background activity, morphology, receptors or biomechanics. No parameters fitted. The direct extracted aBN1 inputs are excitatory. The reduced model is not expected to capture the full inhibitory circuit. Timing/scheduling differs from Brian2 and requires cross-validation before replication claims.
