# AgentQuest One-Sentence Growth Entry

`main.py` is a dependency-free Python 3 program. Running it creates the
`/output` directory if needed and writes a single sentence to
`/output/entry.txt` as UTF-8 text.

The idea: fuse AgentQuest's two core actions into one loop. Each daily
check-in mints a "shard," and collecting 7 shards within a week
automatically forges that week's achievement badge. Because badges can
only be minted by checking in daily, the check-in habit and the badge
collection grow together instead of competing for attention.

Run it with:

```sh
python3 main.py
```
