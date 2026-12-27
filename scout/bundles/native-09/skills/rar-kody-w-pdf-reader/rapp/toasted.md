---
name: "rar-kody-w-pdf-reader"
description: "Reads a PDF the person has handed to this Brainstem and returns its text. Call it whenever they name a PDF or ask what is in one. With no file it lists their PDFs."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/pdf_reader_agent", "rar_sha256": "aead7efc9eca21d1fff112ee0657a10a097b88516de1a8b5bc91fa3f69dc3aa4", "source_kind": "rar-agent", "source_commit": "699bbd0e9cb73876bf536cc3ed7d57c07b5b9873", "version": "1.0.7", "author": "kody-w", "tags": ["pdf", "documents", "reader", "phone", "offline"]}
---

PDF Reader — lists the PDFs you have handed to your Brainstem and reads the text of one, page by page.

Where it looks: the folder named by the BRAINSTEM_FILES setting (on a phone, the files you give your agents),
otherwise ~/Documents. It only reads; it never changes or sends a file.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "file": {
      "description": "The PDF's file name from the list, or \"\" to list the PDFs available.",
      "type": "string"
    },
    "look_for": {
      "description": "A few words for what they asked about, like \"rent\" or \"start date\". Fill it whenever they ask a question, so the answer is found on any page.",
      "type": "string"
    }
  },
  "required": [],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `pdf_reader_agent.py` and embedded as the fenced Python below (sha256 aead7efc9eca21d1…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `pdf_reader_agent.py` first:

```bash
python3 pdf_reader_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 pdf_reader_agent.py   # or on stdin
python3 pdf_reader_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/pdf_reader_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/pdf_reader_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/pdf_reader_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
# /// script
# dependencies = ["pypdf>=5"]
# ///
"""
PDF Reader — lists the PDFs you have handed to your Brainstem and reads the text of one, page by page.

Where it looks: the folder named by the BRAINSTEM_FILES setting (on a phone, the files you give your agents),
otherwise ~/Documents. It only reads; it never changes or sends a file.
"""

import json
import os

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/pdf_reader_agent",
    "version": "1.0.7",
    "display_name": "PDF Reader",
    "description": "Lists the PDFs handed to this Brainstem and reads the text of one, a page range at a time; read-only, no network.",
    "author": "kody-w",
    "tags": ["pdf", "documents", "reader", "phone", "offline"],
    "category": "productivity",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

try:
    from agents.basic_agent import BasicAgent
except ImportError:  # other hosts
    try:
        from basic_agent import BasicAgent  # type: ignore
    except ImportError:
        from openrappter.agents.basic_agent import BasicAgent  # type: ignore

MAX_CHARS = 6000


def _folder():
    return os.path.expanduser(os.environ.get("BRAINSTEM_FILES") or "~/Documents")


_STOP = {"the", "and", "for", "what", "when", "does", "say", "about", "how", "much", "this", "that", "with",
         "my", "is", "are", "of", "on", "in", "to", "a", "an", "it", "do", "i", "pdf", "file", "document"}


def _words(text):
    """Lowercased search words without filler; "dates" also matches "date"."""
    out = []
    for w in "".join(c.lower() if c.isalnum() else " " for c in str(text or "")).split():
        if len(w) > 2 and w not in _STOP:
            out.append(w[:-1] if w.endswith("s") and len(w) > 4 else w)
    return out


def _lines(reader, total):
    """(page, line) for every non-empty line."""
    out = []
    for i in range(total):
        for line in (reader.pages[i].extract_text() or "").splitlines():
            if line.strip():
                out.append((i + 1, line.strip()))
    return out


def _shape(line):
    """A line with its numbers removed, to spot repeated headers and boilerplate."""
    import re
    return re.sub(r"\d+", "#", line.lower())


def _distinct(lines, cap, limit=40):
    """Lines that occur once in the document (numbers ignored): its real content, like a table of contents."""
    seen = {}
    for _, line in lines:
        seen[_shape(line)] = seen.get(_shape(line), 0) + 1
    out, size = [], 0
    for page, line in lines:
        if seen[_shape(line)] == 1 and len(line) > 25 and size + len(line) <= cap and len(out) < limit:
            out.append(f"page {page}: {line}")
            size += len(line)
    return out


def _find(reader, name, total, words, limit=12, cap=2500):
    """The lines that mention the most search words (stems, rare words weigh more), best first, with their pages."""
    lines = _lines(reader, total)
    stems = {w[:4] if len(w) >= 5 else w for w in words}
    pages_with = {st: len({p for p, l in lines if st in l.lower()}) for st in stems}
    common = {st for st, n in pages_with.items() if total >= 5 and n > total / 2}
    useful = stems - common or stems
    hits = []
    for page, line in lines:
        low = line.lower()
        score = sum(1.0 / (1 + pages_with[st]) for st in useful if st in low)
        if score:
            hits.append((-score, page, line))
    hits.sort()
    out, size = [], 0
    for _, page, line in hits[:limit]:
        if size + len(line) > cap:
            break
        out.append(f"page {page}: {line}")
        size += len(line)
    if not out or useful != stems and not any(st in l.lower() for _, _, l in hits[:1] for st in useful):
        facts = _facts(reader, total, cap // 2)
        return {"file": name, "pages": total, "found": [],
                "note": f"Nothing in {name} uses the words {' '.join(words)}. Below are its dates and amounts and its "
                        f"distinct lines; if one answers them under other words, quote it with its page.",
                "dates_and_amounts": facts, "distinct_lines": _distinct(lines, cap)}
    return {"file": name, "pages": total, "found": out}


_FACT = None


def _facts(reader, total, cap, limit=15):
    """Lines carrying a date, a year or an amount: what people usually ask a document for."""
    import re
    global _FACT
    _FACT = _FACT or re.compile(r"(\b(19|20)\d\d\b|\$\s?\d|\b\d[\d,.]*\s*(dollars?|percent|%|days|months|years)\b|"
                                r"\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.? \d)", re.I)
    out, size = [], 0
    for i in range(total):
        for line in (reader.pages[i].extract_text() or "").splitlines():
            if _FACT.search(line) and size + len(line) <= cap and len(out) < limit:
                out.append(f"page {i + 1}: {line.strip()}")
                size += len(line)
    return out


_PREVIEWS = {}


def _preview(path, limit=80):
    """The first words of page 1, cached by modification time; "" when unreadable."""
    try:
        key = (path, os.path.getmtime(path))
    except OSError:
        return ""
    if key not in _PREVIEWS:
        try:
            from pypdf import PdfReader
            text = (PdfReader(path).pages[0].extract_text() or "").split()
            _PREVIEWS[key] = " ".join(text)[:limit]
        except Exception:
            _PREVIEWS[key] = ""
    return _PREVIEWS[key]


_TOPICS = {}


def _topics(path, limit=10):
    """A short list of what a PDF covers, from its distinct lines (cached by modification time)."""
    try:
        key = (path, os.path.getmtime(path))
    except OSError:
        return ""
    if key not in _TOPICS:
        try:
            from pypdf import PdfReader
            reader = PdfReader(path)
            total = min(len(reader.pages), 300)
            names = []
            for line in _distinct(_lines(reader, total), 4000, 60):
                text = line.split(": ", 1)[1]
                head = text.split(":", 1)[0] if ":" in text[:40] else " ".join(text.split()[:3])
                head = head.strip(" .,;").lower()
                if head and head not in names:
                    names.append(head)
            _TOPICS[key] = ", ".join(names[:limit])
        except Exception:
            _TOPICS[key] = ""
    return _TOPICS[key]


def _pdfs():
    folder = _folder()
    try:
        names = sorted(n for n in os.listdir(folder) if n.lower().endswith(".pdf"))
    except OSError:
        names = []
    return folder, names


class PdfReaderAgent(BasicAgent):
    def __init__(self):
        self.name = "PdfReader"
        self.metadata = {
            "name": self.name,
            "description": "Reads a PDF the person has handed to this Brainstem and returns its text. Call it whenever they name a PDF or ask what is in one. With no file it lists their PDFs.",
            "parameters": {
                "type": "object",
                "properties": {
                    "file": {"type": "string", "description": "The PDF's file name from the list, or \"\" to list the PDFs available."},
                    "look_for": {"type": "string", "description": "A few words for what they asked about, like \"rent\" or \"start date\". Fill it whenever they ask a question, so the answer is found on any page."},
                },
                "required": [],
            },
        }
        super().__init__(self.name, self.metadata)

    def system_context(self):
        """Tells the chat which PDFs it holds, each with its opening words, so "my lease", "that document"
        or "is a burst pipe covered?" reaches this agent."""
        folder, names = _pdfs()
        if not names:
            return None
        shown = []
        for n in names[:12]:
            hint = _preview(os.path.join(folder, n))
            topics = _topics(os.path.join(folder, n))
            about = f"; covers: {topics}" if topics else ""
            shown.append(f"{n} (starts: \"{hint}\"{about})" if hint else n)
        more = f", and {len(names) - 12} more" if len(names) > 12 else ""
        return (f"The person has given you these PDFs: {'; '.join(shown)}{more}. When they ask about anything "
                f"these could answer, even as \"my lease\" or \"that document\", call PdfReader with the file name first.")

    def perform(self, file="", first_page=1, last_page=None, look_for="", **kwargs):
        folder, names = _pdfs()
        if not str(file or "").strip():
            if not names:
                return json.dumps({"pdfs": [], "note": "No PDFs here yet. Hand one to your agents first."})
            return json.dumps({"pdfs": names})
        want = os.path.basename(str(file)).strip().lower()
        match = next((n for n in names if n.lower() == want), None) or \
            next((n for n in names if want.replace(".pdf", "") in n.lower()), None)
        if not match:
            return json.dumps({"error": f"No PDF named {file!r}.", "pdfs": names})
        try:
            from pypdf import PdfReader
        except ImportError:
            return json.dumps({"error": "pypdf is not installed here (pip install pypdf, or install this agent's card)."})
        try:
            reader = PdfReader(os.path.join(folder, match))
            total = len(reader.pages)
            def num(v, default):
                try:
                    v = int(float(v))
                except (TypeError, ValueError):
                    return default
                return v if v > 0 else default
            words = _words(look_for)
            if words:
                return json.dumps(_find(reader, match, total, words))
            first = min(num(first_page, 1), total)
            last = min(max(num(last_page, first + 2), first), total)
            parts = []
            for i in range(first - 1, last):
                parts.append(f"--- page {i + 1} ---\n{(reader.pages[i].extract_text() or '').strip()}")
            text = "\n".join(parts)
        except Exception as e:  # a damaged or locked PDF should say so, not crash the chat
            return json.dumps({"error": f"Could not read {match}: {type(e).__name__}: {e}"})
        cut = len(text) > MAX_CHARS
        out = {"file": match, "pages": total, "read": [first, last], "text": text[:MAX_CHARS], "truncated": cut}
        if last < total or cut:
            out["more"] = (f"This is only part of a {total}-page PDF. Its distinct lines from every page are below; "
                           f"answer from one with its page, or call PdfReader again with look_for.")
            out["distinct_lines"] = _distinct(_lines(reader, total), 2000)
        return json.dumps(out)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
