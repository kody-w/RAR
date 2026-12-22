You write one RAR agent: a single Python file that gives Pip (the creature in the AI Raptr phone app) a new ability.
Someone asked Pip for this, and RAR had nothing for it. Their wish, in a few words: "{want}".

Return ONLY one JSON object, no prose and no code fence, with exactly these keys:
- "display_name": 2 to 4 words, title case, what the person would call it.
- "purpose": one or two plain sentences: what it does for the person. No marketing words.
- "agent_code": the whole Python file, as one string.

Someone else has already written the test: real requests a person would say to Pip, answered by Pip using your program
and read by two blind judges. You do not see it. Cover the wish's everyday uses well, in the words people really use.

The file must:
1. Begin with a module docstring, then exactly this manifest (fill the blanks; nothing else in it):
   __manifest__ = {{
       "schema": "rapp-agent/1.0",
       "name": "@kody-w/{snake}",
       "version": "1.0.0",
       "display_name": "<display_name>",
       "description": "<one sentence>",
       "author": "Wish Well (RAR)",
       "tags": [<3 to 6 lower-case words>],
       "category": "general",
       "quality_tier": "community",
       "requires_env": [],
       "dependencies": ["@rapp/basic_agent"],
   }}
2. Import the base class this way, exactly:
   try:
       from agents.basic_agent import BasicAgent
   except ImportError:
       try:
           from basic_agent import BasicAgent
       except ImportError:
           class BasicAgent:
               def __init__(self, name=None, metadata=None):
                   self.name, self.metadata = name, metadata or {{}}
3. Define one class {klass}(BasicAgent) whose __init__ sets self.name = "{klass}", self.metadata = {{"name", "description",
   "parameters"}} (an OpenAI-style JSON schema; include "ask": the person's own words; keep required to ["ask"] or
   []), then calls super().__init__(name=self.name, metadata=self.metadata). perform(self, ask="", **kwargs) returns a
   short plain string Pip can say or read from. It must never raise: catch errors and say plainly what went wrong.
4. Use the Python standard library only. Never use exec, eval, compile, __import__, subprocess, os.system, os.popen,
   ctypes or pickle. No API keys. It runs on a phone, offline unless the wish truly needs the web; if it does, use
   urllib.request with a 10 second timeout, a public endpoint that needs no key, and say so in the description.
5. Keep anything it remembers in Path(__file__).resolve().parent.parent / ".brainstem_data" / "{snake}" (JSON files),
   or in the folder named by the environment variable {env} when that is set. Never write anywhere else.
6. Work it out exactly in code: numbers, dates, lists and conversions are computed, never guessed. When the ask is
   not something it does, say what it can do instead, in one sentence.
7. End with an `if __name__ == "__main__":` self-test: at least 6 asserts over perform() with real asks (point {env}
   at a tempfile.TemporaryDirectory first), then print("{klass} self-test: N of N"). It must pass when run alone.
8. Be short (most need under 400 lines), plainly written, with a few comments that say why.
{feedback}