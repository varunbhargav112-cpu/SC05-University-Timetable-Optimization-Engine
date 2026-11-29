"""Genetic algorithm core for the SC05 timetable engine (Product V1)."""
import random
"""Genetic algorithm core for the SC05 timetable engine (Product V1)."""
import random
import pandas as pd

SEED = 42

SEED = 42


def make_events(courses):
    events = []
    cols = courses.columns
    for idx, row in courses.reset_index(drop=True).iterrows():
        cid = row["course_id"] if "course_id" in cols else f"C{idx + 1}"
        for s in range(int(row["weekly_sessions"])):
            events.append({
                "course": cid,
                "session": s + 1,
                "duration": int(row["duration_slots"]),
                "students": int(row["students"]),
                "cohort": row["cohort_id"] if "cohort_id" in cols else None,
                "faculty": row["faculty_id"] if "faculty_id" in cols else None,
                "room_type": row["required_room_type"] if "required_room_type" in cols else None,
            })
    return events


def _room_ok(ev, rooms, r):
    if rooms["capacity"].iloc[r] < ev["students"]:
        return False
    if ev["room_type"] and "room_type" in rooms.columns:
        return rooms["room_type"].iloc[r] == ev["room_type"]
    return True


def score(timetable, events, rooms, slots):
    hard, soft, unplaced = 0, 0.0, 0
    busy = {}
    for gene, ev in zip(timetable, events):
        if gene is None:
            unplaced += 1
            continue
        start, room = gene
        if start + ev["duration"] > len(slots):
            hard += 1
        else:
            if slots["day"].iloc[start] != slots["day"].iloc[start + ev["duration"] - 1]:
                hard += 1
            for t in range(start, start + ev["duration"]):
                if str(slots["preferred"].iloc[t]).lower() != "yes":
                    soft += 0.5
        if not _room_ok(ev, rooms, room):
            hard += 1
        else:
            soft += (rooms["capacity"].iloc[room] - ev["students"]) * 0.01
        for t in range(start, start + ev["duration"]):
            keys = [("room", room), ("cohort", ev["cohort"]),
                    ("faculty", ev["faculty"]), ("course", ev["course"])]
            for key in keys:
                if key[1] is None:
                    continue
                if busy.get((key, t)):
                    hard += 1
                busy[(key, t)] = 1
    return hard, round(soft, 2), unplaced


def run_ga(events, rooms, slots, seed=SEED, pop_size=80, generations=120):
    rng = random.Random(seed)
    n = len(slots)
    feasible = [[r for r in range(len(rooms)) if _room_ok(e, rooms, r)] for e in events]

    def gene(i):
        e = events[i]
        if not feasible[i] or e["duration"] > n:
            return None
        return (rng.randint(0, n - e["duration"]), rng.choice(feasible[i]))

    def fitness(tt):
        h, s, _ = score(tt, events, rooms, slots)
        return h * 1000 + s

    pop = [[gene(i) for i in range(len(events))] for _ in range(pop_size)]
    history = []
    for _ in range(generations):
        pop.sort(key=fitness)
        history.append(round(fitness(pop[0]), 2))
        if score(pop[0], events, rooms, slots)[0] == 0 and len(history) > 30:
            break
        nxt = pop[:2]
        while len(nxt) < pop_size:
            a = min(rng.sample(pop, 3), key=fitness)
            b = min(rng.sample(pop, 3), key=fitness)
            cut = rng.randint(1, max(1, len(events) - 1))
            child = a[:cut] + b[cut:]
            for i in range(len(child)):
                if rng.random() < 0.05:
                    child[i] = gene(i)
            nxt.append(child)
        pop = nxt
    pop.sort(key=fitness)
    history.append(round(fitness(pop[0]), 2))
    return pop[0], history


def timetable_to_frame(timetable, events, rooms, slots):
    rows = []
    for gene, ev in zip(timetable, events):
        row = {"course": ev["course"], "session": ev["session"],
               "cohort": ev["cohort"], "faculty": ev["faculty"],
               "students": ev["students"]}
        if gene is None:
            row.update(status="UNPLACED", room=None, start_slot=None, end_slot=None)
        else:
            start, room = gene
            if "room_id" in rooms.columns:
                rname = rooms["room_id"].iloc[room]
            else:
                rname = f"R{room + 1}"
            row.update(status="placed", room=rname, start_slot=start,
                       end_slot=start + ev["duration"] - 1)
        rows.append(row)
    return pd.DataFrame(rows)
