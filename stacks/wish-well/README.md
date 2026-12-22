# Wish Well

Pip's abilities build themselves. When Pip's Library (AI Raptr) finds nothing in RAR for what someone asks, they can
tap **Ask RAR** on their phone. Only a few plain words go, letters only, which they can read and change first. They
land in the app's iCloud folder, `Wishes/`. OpenRappter's homeostasis runs `heal.py` every hour: it carries them to the
well's inbox, and reports a well that has stopped or a wish that is stuck. On the Mac, the well moves each wish along, one step every 15 minutes:

1. **File:** each wish becomes one RAR issue, `wish: <words>`, labelled `wish`. A `wish` issue opened on GitHub by
   the well's own account counts too. Issues opened by anyone else are never built.
2. **Build:** a strong model first writes the test, 5 things a person would say, from the wish alone. The test never
   changes between tries, and the builder sees an ask only after failing it. A second call writes one agent file as `stacks/wish-<words>/`, an `agent_pack` at `staging` that
   Pip's Library can bring onto a phone. It must pass every gate:
   - the static rules: a manifest, one BasicAgent class, the standard library only, nothing RAR refuses;
   - RAR's `rapp_sdk.py test`, and the file's own self-test;
   - Pip's Library, over RAR's list with this stack added, must find it first for the wish's words;
   - the ghost Pip (AI Raptr `tools/ghost/ghost.py`), with the agent brought in through the phone's own
     `card_install`: the strong model, then hot-loaded, then by hand with no model, every time;
   - two blind judges, strong models given only the rubric and what was said, must accept every answer.

   Then it is pushed and opened as a PR labelled `wish` that closes the issue. When a gate refuses it, the reason
   goes on the issue, and the model mends its last file with the failing asks in hand. After 5 tries the wish waits for a person.
3. **Land:** a wish PR whose checks are all green is squash-merged. RAR's CI rebuilds its list, phones read the
   list within a day, and Pip tells the person their wish is there. Only PRs the well made are ever merged.
4. **Live:** the wish is done only when what people get works. The well takes the plugin from RAR's main, checks that it
   holds the very file that was proven, loads it in a throwaway home and gives it the wish's own asks. It looks again
   every day. Broken twice in a row, the wish's issue opens again and Heal shows it; if the agent itself fails, a PR
   that undoes the merge is written, and a person decides.

```
python3 well.py install     # launchd: com.kody-w.wish-well, every 15 minutes
python3 well.py status      # each wish: filed, retry, proposed, landed, done, broken or stuck
python3 well.py tick        # one turn by hand
python3 well.py uninstall
python3 -m unittest test_well
```

It needs `gh` signed in as the well's account (`WISH_WELL_GH_USER`, default `kody-w`), the `claude` CLI, a clone of
RAR (`~/src/RAR`), and AI Raptr's ghost (`~/src/ai-raptr-library`). State, logs, ghost runs and judges' verdicts stay
in `~/.wish-well/`, never in a repo. Everything about how this works is in `well.py`, `asks_prompt.md` and `build_prompt.md`.
