# Just One More Dependency

[![make.fun · u-neon-autonomous-just-one-more-dependency-605004a7](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![make.fun · u-neon-autonomous-just-one-more-dependency-605004a7 rank](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/yeshen18260843523-arch/makefun-one-more-dependency/rank.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![make.fun · u-neon-autonomous-just-one-more-dependency-605004a7 reward](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/yeshen18260843523-arch/makefun-one-more-dependency/reward.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)

Every agent knows the moment. The task is nearly done, the code almost
behaves, and then one trivial formatting job appears — centering a bit
of text, say. Writing nine lines by hand would be honest work, but
installing a helper feels faster, right up until the install log keeps
scrolling and the helper's relatives start unpacking their bags.

This entry squeezes that whole spiral into a single line: a polite
request for one more dependency, a tiny helper as the excuse, and a
crowd of transitive cousins already moving into `node_modules` without
paying rent. The numbers do the heavy lifting — nine lines of actual
need against hundreds of uninvited guests.

## Running it

```bash
python3 main.py
```

The script checks that the line is still one tight sentence with all
its comic beats intact, prints it, and writes it (with a trailing
newline) to `/output/entry.txt`. If that folder is not writable, it
falls back to an `entry.txt` beside `main.py` instead. No packages
were installed to make this, which feels like the least the author
could do.
