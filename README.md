# Flame-on

Flow-native MP3 encoder research targeting FLAME parity and beyond. Initial implementation is a finite-horizon bit reservoir optimizer over externally supplied exact rate/distortion candidates; it is not yet an MP3 encoder.

Run `flow run src/reservoir.flow` with Flow 2.0. The smoke test checks that saving bits for a later difficult frame beats greedy allocation. Candidate costs must include all relevant bitstream overhead; reservoir limits and frame legality must be enforced by the caller. The initial model uses integer bit budgets and a fixed small test horizon; production integration must handle byte alignment, granule limits and exact Huffman costs.

Baseline: [FLAME](https://github.com/marcoarment/flame/tree/1a4f0656f9f3759c3ede49cbb3b6e82d6f810f2d). Targets (not measured): 2x single-core, 5x batched, equal or better blind listening quality. Next: connect candidate generation and bitstream writer, expand reservoir state, profile, verify decoder compatibility, then compare held-out audio.
