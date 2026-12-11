SESSION_PATTERN_MAP_2026-12-11_CUBIC_SVCT_HYBRID_REFINED
America/New_York 2026-12-11T15:09:20-05:00

Okay, then how about this:
I’d keep the cubic brain resident and call spherical SVCT when a signal carries geometry. That’s the design I’d start with on the Pi 5. I’d change the proposal’s reasoning about performance, what belongs in the sphere, and when a larger device should use it.

1. The performance claim is ahead of the evidence. Integer routing gives Shepherd a simple, predictable path. The record doesn’t show that angle calculations would make the Pi 5 voice loop stall. I’d keep slow or bursty USB and GPIO reads, geometry calculations, and storage writes off the listening path. Then I’d measure missed audio, queue depth, and turn latency with those inputs active. Also, obstruction refusal was reported in the cube tests. Axis-permutation symmetry is still an open check.
2. Route signals by what they measure. A USB microphone can supply a wake-confidence score. That score belongs at a threshold gate. A microphone array that supplies a direction of arrival gives SVCT a bearing to work with. Likewise, a vibration frequency identifies a band, while phase requires a reference. Each adapter should identify the source and preserve the observation before the cubic dispatcher decides whether to call the geometry routine.
3. Keep the magnitude with the observation. SVCT can derive radius, angle, or a sector address from that observation when needed. I’d make the mapping specify its coordinate frame, bin boundaries, and revision. Two distinct cubic cells can fall in the same spherical bin, so a reverse lookup may return several candidates. And SVCT address 0 can identify the origin cell even when a particular observation supplies no direction. Those are separate states.
4. Keep the two gates at their proper boundaries. A broken prior hash should block an append to the affected provenance chain. An open proven defect should block sealing the affected revision. Making either one a blanket gate on every transition could stop Shepherd from listening or reporting the fault.

On the Pi 5, I’d keep the USB and GPIO adapters, cubic dispatcher, and a small SVCT lookup table resident, then invoke geometry through a GOSUB or its Python/C++ equivalent. On the A15, Orin, or another device, I’d use the same contracts and keep a spherical working set warm when the job repeatedly uses it, as with bearing fusion or spatial tracking. The workload should decide what stays resident.

The first integration test I’d run is one USB input and one GPIO input arriving while Shepherd completes a voice turn. Give one input a genuine directional measurement so it exercises SVCT. Verify that both sources retain their identities, replay resolves to the same cell IDs, and Shepherd returns to listening. That would tell us more about this architecture on your Pi than a standalone sine benchmark.

Pointer only. Bodies on shelves. Do no harm.
Ledger: 1a266b99d67ff50b