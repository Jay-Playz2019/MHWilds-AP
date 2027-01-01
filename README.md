# Monster Hunter Wilds Archipelago

Currently does not include any actual game client, so it's not fully playable without manually sending checks via the console. It's intended for you to have a save file that has beaten HR Zoh Shia. As of right now, this doesn't include any frenzied, arch-tempered or title update monsters (Mizu, Lagi, Seregios, Omega, Gog). Guardian monsters are separate from their base forms, including G. Arkveld.

Currently, when you generate the rando, every license from the Windward Plains is unlocked, meaning you can hunt those monsters from the beginning. Additionally, this means if you unlock another map one appears on, you may immediately hunt any of these monsters. For example, Doshaguma, who appears in the Plains, Forest, and Wyveria, can be hunted immediately, and can be hunted in other locations once they have been unlocked. A deeper explanation of how items and checks are sent out is in the following section.

This is in a super early state, I hope to add more functionality, items, traps, buffs, monsters, and more over time! There is currently no setup guide, as there is no game client, but if you *really* want to use this as a psuedo-manual, download the APWorld, install it by moving it into your `custom_worlds` folder (or double click to run it), and use the options creator to create your yaml.

## Items
### Weapons
Weapons are soft-locked behind a weapon license. Initially, you'll be given one weapon, which is displayed in the generation log. Weapon licenses are turned into multiworld items and can thus be found in anyone's world. Which weapon you use has no effect on checks.

### Monsters
In order to hunt a monster, you need 2 things:
1. Access to the region it can be found in. I'd recommend pulling up a list of where each monster can spawn, or looking at the `!missing` command, as there are a few that aren't necessarily obvious.
2. Its hunting license. Each monster has its own license which allows for hunting it in any location.

### Filler, Buffs & Traps
Currently, these don't actually do anything, but these include:
**Buffs**
- Full heal

**Traps**
- "On the Edge" - reduce health to 1, replace everything with red recoverable health. Should probably be renamed.

There is currently no infinite "fluff" filler item, as the pool is buffeted by buffs and traps, but something like "Guild Reputation" would work.

## Checks
### Monsters
Hunting a monster in each game locale it can appear in while holding its license sends out 2 checks. For example, Nerscylla appears in 3 locales, and has 2 AP locations per locale you can hunt it in. Thus, unlocking Nerscylla's license unlocks a total of 6 checks (assuming you have every locale it appears in).

# TODO Things:
- Add list of locales / AP regions to consistently use throughout
- Add other options like different starting locations, settings, number of checks per monster, etc.
- Separate Zoh Shia from Wyveria by making the Dragontorch its own map? Maybe an option?
- Quest randomizer mode?
- Add a template yaml

# AI Disclosure & Usage
AI (GitHub Copilot) was minimally used only to debug issues, primarily relating to logic and monsters that appear within several regions. I read through, approved, and tested via generation any code it gave.

I would like to keep AI usage to a minimum with this, and I hope to make this APWorld an opportunity for me and others to learn.
