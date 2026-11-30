# Baseline: first-fit

1. Build the events from courses (one event per weekly session).
2. Keep the events in their fixed order.
3. For each event, try timeslots in order, and within each timeslot try rooms in order.
4. Place the event in the first (timeslot, room) that adds no hard violation (room suitable, no clash, fits in the day).
5. If no place works, mark the event as unplaced.
No randomness is used, so the result is the same on every run.
