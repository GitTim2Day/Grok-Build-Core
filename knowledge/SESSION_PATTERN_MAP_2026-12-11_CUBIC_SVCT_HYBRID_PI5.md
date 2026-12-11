SESSION_PATTERN_MAP_2026-12-11_CUBIC_SVCT_HYBRID_PI5
America/New_York 2026-12-11T15:07:50-05:00

I’d build a hybrid. On the Pi 5, I’d make the cubic lattice Shepherd’s working memory and use spherical SVCT whenever a task needs direction, rotation, or angular relationships. Each cell would have one canonical ID, with a cubic address and an SVCT address wherever both apply.

On the Pi 5

Part	What I’d give it
Cubic lattice	Direct cell lookup, neighbor steps, boundary refusal, and deterministic ON GOSUB routing. This is where I’d run the working brain.
Spherical SVCT	The 64-cell address space, angular addition, phase, and radial or directional lookup. Address 0 names the origin cell. A direction query from that origin needs a defined link or orientation.
Shared record	One append-only six-pillar record per event. Both views resolve to that record, so a correction is recorded once.

I’d keep the Pi’s ordinary voice turn on the direct path. “Read the page” can route straight to OCR. A camera observation with a bearing can enter through SVCT, resolve to a cubic cell or channel, then use the same validation and dispatch. I’d let the sphere answer “which direction?” and the cube answer “which cell or routine?” For angular addition, I’d use integer steps or exact ratios of a turn and convert to decimal only where a device or display requires it.

On other devices

* Small controller or sensor node. Use direct routing and a compact table of the SVCT directions the device actually uses. A node that only reports measurements can send its source ID and direction code for Shepherd to resolve.
* Phone or another Pi. Run the same hybrid locally. Use the spherical view when orientation matters and the cubic view for local lookup and dispatch.
* A15 or Jetson. Keep the same address rules and provenance. Use the extra compute for camera processing, larger working grids, and replaying batches of recorded events. The same input and mapping revision should resolve to the same logical cell on every device.

My first Pi 5 proof would be one observation, two lookups, one record. Resolve it by cubic address and by SVCT direction, confirm both return the same cell ID, then rotate the test through the three axes and check that the corresponding routes and refusals rotate with it. That would prove the two geometries can work together on Shepherd.

Pointer only. Bodies on shelves. Do no harm.
Ledger: 1a266b83c66eb4b5