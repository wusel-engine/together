#!/usr/bin/env python3
"""Writes the build orders of good players (../build-orders.md) as plans for the engine's data-driven computer players.

  make.py            writes *.json beside this file
  make.py <engine>   and those that are part of the engine, too, in a checkout of it

A stage ends when everything it wants is begun (or has no place); the next one begins at once, and what is left of the earlier ones gets its boards
first. Numbers are totals, not additions. What earlier stages wanted stays wanted. With "only_plan" the engine builds nothing beside the plan but
towers, houses for people whenever they run short, and something that brings stones or boards when there are none at all. So houses stand in the
plans only once, and storages not at all: a computer player does not yet tell a storage what to keep.
"""
import json, pathlib, sys

W = "woodcutter forester sawmill stonecutter".split()


def wood(w, f, s, c):
    return list(zip(W, (w, f, s, c)))


I = "coal-mine iron-mine iron-smelter weaponsmith gold-mine gold-smelter".split()


def industry(*steps):
    """In steps in which each kind has work: coal first, for without it neither smelters nor the toolsmith go on."""
    return [(what, n) for step in steps for what, n in zip(I, step)]


ORDERS = {
    "vikings-mana": ("Vikings, HGHG with mana", {"magic": 90}, [
        ("Wood", [("home", 1), *wood(4, 2, 2, 1)]),
        ("More wood", wood(9, 5, 2, 1)),
        ("First tools", [*wood(12, 6, 3, 2), ("iron-smelter", 1), ("toolsmith", 1)]),
        ("First mines", [("iron-mine", 1), ("coal-mine", 1), ("sawmill", 4), ("stonecutter", 4)]),
        ("Wood and stone in quantity", [*wood(21, 10, 8, 12), ("hunter", 1)]),
        ("Food and mana", [("farm", 4), ("mill", 2), ("bakery", 4), ("drink", 2), ("well", 3), ("temple-small", 3), ("fisher", 3), ("gold-mine", 1),
                           ("gold-smelter", 1), ("temple-big", 1)]),
        ("Heavy industry and soldiers", [*industry((4, 2, 2, 2, 3, 3)), ("barracks", 1), *industry((6, 3, 3, 4, 4, 7)), ("barracks", 2)]),
        ("Growing", [("hunter", 3), *industry((10, 5, 5, 6, 5, 9), (14, 6, 7, 7, 6, 12)), ("barracks", 3)]),
        ("Another block", [("farm", 8), ("mill", 4), ("bakery", 8), ("drink", 4), ("well", 6), ("temple-small", 5), ("fisher", 6)]),
    ]),
    "vikings-food": ("Vikings with food", {}, [
        ("Wood", [("home", 1), *wood(4, 2, 2, 1)]),
        ("More wood", wood(9, 5, 2, 1)),
        ("First tools", [*wood(12, 6, 3, 2), ("iron-smelter", 1), ("toolsmith", 1)]),
        ("First mines", [("iron-mine", 1), ("coal-mine", 1), ("sawmill", 4), ("stonecutter", 4)]),
        ("Wood and stone in quantity", [*wood(21, 10, 8, 12), ("hunter", 1)]),
        ("Food", [("farm", 6), ("ranch", 2), ("mill", 2), ("well", 2), ("bakery", 4), ("well", 3), ("slaughterhouse", 1), ("farm", 7), ("gold-mine", 3),
                  ("fisher", 3), ("sawmill", 9)]),
        ("Heavy industry and soldiers", [*industry((4, 3, 3, 3, 3, 3)), ("barracks", 1), *industry((8, 5, 5, 5, 4, 6)), ("barracks", 2), ("fisher", 5)]),
        ("More industry", [*industry((12, 6, 6, 6, 5, 9)), ("barracks", 3), *industry((15, 7, 7, 7, 5, 12))]),
        ("Another block of food", [("farm", 14), ("ranch", 4), ("mill", 4), ("well", 6), ("bakery", 8), ("slaughterhouse", 2), ("fisher", 7)]),
        ("Another block of industry", industry((18, 8, 8, 8, 6, 14), (22, 10, 10, 10, 8, 16))),
    ]),
    # Smaller numbers, and the first barracks early. Four maps, two seeds, peace of 90 minutes: 104 soldiers of the third level after an hour, 295
    # after 90 minutes (before 0.5.4862: 88 and 277). With two stonecutters at the beginning one of two towns stood still for half an hour.
    "romans": ("Romans, HGHG, small", {}, [
        ("Wood and stone", [("home", 1), ("stonecutter", 2), *wood(4, 2, 1, 4)]),
        ("More of both", [("woodcutter", 8), ("stonecutter", 6), ("forester", 4), ("sawmill", 3)]),
        ("First tools", [("iron-smelter", 1), ("toolsmith", 1)]),
        ("First mines", [("coal-mine", 1), ("iron-mine", 1)]),
        ("Food", [("farm", 3), ("well", 1), ("mill", 1), ("bakery", 2), ("fisher", 4), ("hunter", 1), ("gold-mine", 1), ("ranch", 1), ("slaughterhouse", 1)]),
        ("Heavy industry and soldiers", [*industry((3, 2, 1, 1, 2, 1)), ("barracks", 1), *industry((5, 3, 3, 3, 5, 4))]),
        ("More wood and stone", wood(12, 6, 4, 6)),
        ("More food", [("farm", 6), ("mill", 2), ("bakery", 4), ("fisher", 6), ("hunter", 2), ("ranch", 2), ("well", 2)]),
        ("More industry", [*industry((6, 3, 3, 3, 5, 5), (8, 4, 4, 4, 8, 7)), ("barracks", 2)]),
        ("Wood and food again", [*wood(16, 8, 6, 8), ("farm", 9), ("mill", 3), ("bakery", 6), ("fisher", 8), ("slaughterhouse", 2), ("ranch", 3), ("well", 3)]),
        ("Industry again", [*industry((9, 5, 5, 5, 8, 9), (10, 6, 6, 7, 10, 10)), ("barracks", 3)]),
    ]),
    # A dozen woodcutters before the first food, and more of everything at the end: 82 and 234 (before 0.5.4869: 64 and 205). In long matches it
    # stays behind the small one until two and a half hours, where both have as many.
    "romans-middle": ("Romans, HGHG, medium", {}, [
        ("Wood and stone", [("home", 1), ("stonecutter", 2), *wood(4, 2, 1, 4)]),
        ("More of both", [("woodcutter", 8), ("stonecutter", 6), ("forester", 4), ("sawmill", 3)]),
        ("First tools", [("iron-smelter", 1), ("toolsmith", 1)]),
        ("First mines", [("coal-mine", 1), ("iron-mine", 1)]),
        ("More wood and stone", wood(12, 6, 4, 6)),
        ("Food", [("farm", 5), ("well", 2), ("mill", 1), ("bakery", 3), ("fisher", 4), ("hunter", 1), ("gold-mine", 1), ("ranch", 1), ("slaughterhouse", 1)]),
        ("Heavy industry and soldiers", [*industry((3, 2, 1, 1, 2, 1)), ("barracks", 1), *industry((6, 3, 3, 3, 5, 4))]),
        ("More wood and food", [*wood(16, 8, 6, 9), ("farm", 8), ("well", 3), ("mill", 2), ("bakery", 5), ("ranch", 2), ("fisher", 6)]),
        ("More industry", [*industry((8, 4, 4, 5, 7, 7)), ("barracks", 2), *industry((12, 6, 6, 7, 9, 10)), ("barracks", 3)]),
        ("Food again", [("farm", 12), ("well", 5), ("mill", 4), ("bakery", 8), ("slaughterhouse", 2), ("ranch", 3), ("fisher", 8)]),
    ]),
    "romans-full": ("Romans, HGHG", {}, [
        ("Wood and stone", [("home", 1), ("stonecutter", 2), *wood(4, 2, 1, 4)]),
        ("More of both", [("woodcutter", 8), ("stonecutter", 6), ("forester", 4), ("sawmill", 3), ("hunter", 1)]),
        ("First tools", [("iron-smelter", 1), ("toolsmith", 1)]),
        ("First mines", [("iron-mine", 1), ("coal-mine", 1)]),
        ("Wood and stone in quantity", [*wood(12, 6, 4, 6), *wood(16, 8, 6, 11)]),
        ("Food", [("farm", 7), ("ranch", 2), ("well", 3), ("mill", 2), ("bakery", 5), ("slaughterhouse", 1), ("gold-mine", 2), ("fisher", 3)]),
        ("Heavy industry and soldiers", [*industry((4, 2, 2, 2, 3, 4)), ("barracks", 1), *industry((8, 4, 4, 4, 4, 8)), ("barracks", 2)]),
        ("More industry", [*industry((12, 6, 6, 7, 5, 10)), ("barracks", 3), *industry((15, 7, 9, 10, 6, 12))]),
        ("Another block of food", [("farm", 14), ("ranch", 4), ("well", 6), ("mill", 4), ("bakery", 10), ("slaughterhouse", 2), ("fisher", 6)]),
    ]),
}

for file, (name, character, stages) in ORDERS.items():
    assert all(len(want) <= 24 for _, want in stages), f"{file}: the engine reads at most 24 wishes of a stage"
    plan = [{"key": i, "name": n, "want": [{"what": w, "count": c} for w, c in want]} for i, (n, want) in enumerate(stages, 1)]
    recipe = {"id": "mind-" + file.replace("-", ""), "name": name, "author": "", "games": ["s4"], "character": {"magic": 0, **character}, "only_plan": True, "plan": plan, "rules": []}
    text = json.dumps(recipe, ensure_ascii=False, indent=1)
    pathlib.Path(__file__).with_name(file + ".json").write_text(text + "\n", encoding="utf-8")
    if len(sys.argv) > 1:
        # those that are part of the engine have the same content under names of their own
        for k in ("id", "name", "author"):
            del recipe[k]
        text = json.dumps(recipe, ensure_ascii=False)
        (pathlib.Path(sys.argv[1]) / "crates/wusel-mind/src/styles" / f"plan-{file}.json").write_text(text + "\n", encoding="utf-8")
