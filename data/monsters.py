from __future__ import annotations
from typing import Any

# Collected from https://github.com/dtlnor/MonsterHunterWildsModding/wiki/Monster-IDs
# NOTE: Does NOT contain title update monsters, and the rando does not currently do 
#     anything for frenzied or AT forms. Maybe in the future?

# NOTE: Zoh Shia is currently lumped in with Wyveria / RUINS_MONSTERS, maybe eventually we can have 
#     the torch as its own location?

MONSTERS: tuple[dict[str, Any], ...] = (
    {"name": "Rathian", "enum_name": "EM0001_00_0", "tags": []},
    {"name": "Rathalos", "enum_name": "EM0002_00_0", "tags": []},
    {"name": "Guardian Rathalos", "enum_name": "EM0002_50_0", "tags": ["Guardian"]},
    {"name": "Gravios", "enum_name": "EM0005_00_0", "tags": []},
    {"name": "Yian Kut-Ku", "enum_name": "EM0008_00_0", "tags": ["HasFrenzied"]},
    {"name": "Gypceros", "enum_name": "EM0009_00_0", "tags": ["HasFrenzied"]},
    {"name": "Congalala", "enum_name": "EM0021_00_0", "tags": []},
    {"name": "Blangonga", "enum_name": "EM0022_00_0", "tags": ["HasFrenzied"]},
    {"name": "Nerscylla", "enum_name": "EM0070_00_0", "tags": ["HasFrenzied"]},
    {"name": "Gore Magala", "enum_name": "EM0071_00_0", "tags": []},
    {"name": "Guardian Fulgur Anjanath", "enum_name": "EM0100_51_0", "tags": ["Guardian"]},
    {"name": "Guardian Ebony Odogaron", "enum_name": "EM0113_51_0", "tags": ["Guardian"]},
    {"name": "Doshaguma", "enum_name": "EM0150_00_0", "tags": []},
    {"name": "Guardian Doshaguma", "enum_name": "EM0150_50_0", "tags": ["Guardian"]},
    {"name": "Balahara", "enum_name": "EM0151_00_0", "tags": []},
    {"name": "Chatacabra", "enum_name": "EM0152_00_0", "tags": []},
    {"name": "Quematrice", "enum_name": "EM0153_00_0", "tags": []},
    {"name": "Lala Barina", "enum_name": "EM0154_00_0", "tags": []},
    {"name": "Rompopolo", "enum_name": "EM0155_00_0", "tags": []},
    {"name": "Rey Dau", "enum_name": "EM0156_00_0", "tags": ["Apex", "HasArchTempered"]},
    {"name": "Uth Duna", "enum_name": "EM0157_00_0", "tags": ["Apex", "HasArchTempered"]},
    {"name": "Nu Udra", "enum_name": "EM0158_00_0", "tags": ["Apex", "HasArchTempered"]},
    {"name": "Ajarakan", "enum_name": "EM0159_00_0", "tags": []},
    {"name": "Arkveld", "enum_name": "EM0160_00_0", "tags": []},
    {"name": "Guardian Arkveld", "enum_name": "EM0160_50_0", "tags": ["Guardian"]},
    {"name": "Hirabami", "enum_name": "EM0161_00_0", "tags": ["HasFrenzied"]},
    {"name": "Jin Dahaad", "enum_name": "EM0162_00_0", "tags": ["Apex", "HasArchTempered", "Non-Randomizable"]},
    {"name": "Xu Wu", "enum_name": "EM0163_00_0", "tags": []},
    {"name": "Zoh Shia", "enum_name": "EM0164_50_0", "tags": ["Non-Randomizable"]},
)

PLAINS_MONSTERS: frozenset[str] = frozenset(
    ["Arkveld", "Balahara", "Chatacabra", "Doshaguma", "Gypceros", "Quematrice", "Rathian", "Rey Dau"]
)

FOREST_MONSTERS: frozenset[str] = frozenset(
    ["Arkveld", "Congalala", "Doshaguma", "Lala Barina", "Rathalos", "Rathian", "Uth Duna", "Yian Kut-Ku"]
)

BASIN_MONSTERS: frozenset[str] = frozenset(
    ["Ajarakan", "Arkveld", "Gravios", "Gypceros", "Nerscylla", "Nu Udra", "Rathalos", "Rathian", "Rompopolo"]
)

CLIFFS_MONSTERS : frozenset[str] = frozenset(
    ["Arkveld", "Blangonga", "Gore Magala", "Hirabami", "Jin Dahaad", "Nerscylla", "Yian Kut-Ku"]
)

RUINS_MONSTERS: frozenset[str] = frozenset(
    ["Ajarakan", "Arkveld", "Congalala", "Doshaguma", "Gravios", "Guardian Arkveld", "Guardian Doshaguma", 
     "Guardian Ebony Odogaron", "Guardian Fulgur Anjanath", "Guardian Rathalos", "Gypceros", 
     "Hirabami", "Lala Barina", "Nerscylla", "Quematrice", "Rathalos", "Xu Wu", "Zoh Shia"]
)
