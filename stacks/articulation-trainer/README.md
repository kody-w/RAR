# Articulation Trainer

A 3 minute speech game. Tap the mouth, say the word out loud, tap when it is clear. It picks the sound, keeps the
time, levels you up and stops by itself.

**Somebody handed you this card?** You need no internet and no account.

1. **Play:** press **Save play-articulation-trainer.html** and open the saved file in a browser on a computer. Your
   progress stays in that browser.
2. **Add it to your AI:** press **Save articulation_trainer_agent.py** and drop that file onto your Brainstem's page.
   Then say "I have a break".

**Pass it on:** send the `.card.html` file itself by AirDrop, USB stick or email. It holds everything above, checks
its own files, and has nobody's practice in it. Your own progress is in your browser and in your own copy of the
agent, so hand on the card and not those.

Practice only, not an assessment. If a sound stays hard, if speech changes suddenly, or if speaking hurts, see a
speech-language pathologist or doctor.

For maintainers: the agent is a declared copy of `agents/@kody-w/articulation_trainer_agent.py`, which the notary
refreshes. The game is that agent's `app` page with no practice in it. After a new version, write it again, set the
pack's version to the agent's and update its hash; `tests/test_articulation_trainer.py` compares them.
