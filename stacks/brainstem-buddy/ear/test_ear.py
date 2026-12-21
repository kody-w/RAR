"""The ear on a real screen's text: quiet when the twin is quiet; hears a bubble beside it; never Claude's replies,
the person's typing, status lines or the sprite."""
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ear  # noqa: E402

# OCR rows from a real screenshot of Claude Code's terminal (VS Code, fullscreen TUI), trimmed to the bottom area.
SCREEN = [
    {"x": 743, "y": 1110, "text": "• Yes, it's needed. Without it the twins only stay in step when you carry lines by hand, and", "h": 30, "w": 2650},
    {"x": 743, "y": 1761, "text": "* Twisting... (34s • 1 2.2k tokens)", "h": 30, "w": 467},
    {"x": 778, "y": 1791, "text": "L Tip: Use /btw to ask a side question without interrupting Claude", "h": 30, "w": 939},
    {"x": 743, "y": 1872, "text": "› and really our buddy and", "h": 30, "w": 396},
    {"x": 808, "y": 1927, "text": "auto mode on (shift+tab to cycle)", "h": 30, "w": 472},
    {"x": 3300, "y": 1840, "text": "/ * * \\", "h": 30, "w": 90},
    {"x": 3296, "y": 1944, "text": "ghost", "h": 26, "w": 70},
]


class Ear(unittest.TestCase):
    def test_quiet_twin_is_not_heard(self):
        self.assertEqual(ear.pick(SCREEN), [])

    def test_a_bubble_beside_it_is_heard_whole(self):
        bubble = [{"x": 2700, "y": 1800, "text": "ooh, you're cloning me", "h": 30, "w": 400},
                  {"x": 2700, "y": 1831, "text": "into a card now?", "h": 30, "w": 300}]
        self.assertEqual(ear.utterance(ear.pick(SCREEN + bubble)), "ooh, you're cloning me into a card now?")

    def test_claude_reply_and_typing_never_heard(self):
        typed = [dict(SCREEN[3], text="› " + "x" * 200, w=3000)]
        self.assertEqual(ear.pick(SCREEN[:3] + typed + SCREEN[4:]), [])

    def test_claude_code_notices_are_not_the_twin(self):   # both were heard live by mistake on 2026-12-21
        for notice in ("copied 187 chars to clipboard", "stop hook problem • ctrlto to see"):
            row = {"x": 2700, "y": 1800, "text": notice, "h": 30, "w": 500}
            self.assertEqual(ear.pick(SCREEN + [row]), [], notice)

    def test_no_prompt_no_hearing(self):
        self.assertEqual(ear.pick([r for r in SCREEN if not r["text"].startswith("›")]), [])



class Pet(unittest.TestCase):
    def run_frames(self, frames, dt=0.4):
        w, out = ear.PetWatch(), []
        for i, v in enumerate(frames):
            out.append(w.step(v, i * dt))
        return out

    def test_a_flash_is_one_pet(self):        # real frames: idle 0, pet 80 for about a second
        self.assertEqual(sum(self.run_frames([0, 0, 80, 80, 80, 0, 0])), 1)

    def test_two_clicks_far_apart_are_two_pets(self):
        self.assertEqual(sum(self.run_frames([0, 80, 0] + [0] * 10 + [80, 0])), 2)

    def test_clicks_close_together_are_one_pet(self):
        self.assertEqual(sum(self.run_frames([0, 80, 0, 80, 0])), 1)

    def test_lingering_text_is_never_a_pet(self):
        self.assertEqual(sum(self.run_frames([0] + [80] * 20 + [0, 0])), 0)

    def test_a_full_screen_of_text_is_not_lit(self):
        self.assertEqual(sum(self.run_frames([0, 5000, 0])), 0)


if __name__ == "__main__":
    unittest.main()
