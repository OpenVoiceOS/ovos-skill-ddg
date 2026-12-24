"""Compare the tables, lists and sentences of the pages with the source files."""
import ast
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCALE = ROOT / "ovos_skill_ddg" / "locale"
LEADERS = ("pt-PT", "pt-BR", "es-CO", "fr-FR", "it-IT", "de-DE", "nl-NL",
           "da-DK", "kab", "hi-IN", "bn-IN", "mwr")

errors = []


def check(what, documented, source):
    print(f"{what}: {source}")
    if documented != source:
        errors.append(f"{what}\n  pages:  {documented}\n  source: {source}")


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def resource(lang, name):
    text = (LOCALE / lang / name).read_text(encoding="utf-8")
    return [line.strip() for line in text.splitlines()
            if line.strip() and not line.startswith("#")]


def section(page, title):
    return read(page).split(f"\n## {title}\n")[1].split("\n## ")[0]


def rows(page, title):
    cells = [[c.strip() for c in line.strip("|").split("|")]
             for line in section(page, title).splitlines() if line.startswith("|")]
    return cells[2:]


def matches(sentence, lang):
    for template in resource(lang, "search_duck.intent"):
        pattern = re.escape(template).replace(re.escape("{query}"), ".+")
        if re.fullmatch(pattern, sentence, re.IGNORECASE):
            return True
    return False


# facts of the code
tree = ast.parse(read("ovos_skill_ddg/__init__.py"))
decorators = {}
for node in ast.walk(tree):
    if isinstance(node, ast.FunctionDef):
        for dec in node.decorator_list:
            if isinstance(dec, ast.Call):
                decorators[dec.func.id] = dec
intent = decorators["intent_handler"]
priority = ast.literal_eval(decorators["fallback_handler"].keywords[0].value)
blacklist = ast.literal_eval(intent.keywords[0].value)

answers = read("docs/answers.md")
check("intent file",
      re.search(r"Sentence of `([^`]+)`", read("docs/voice-commands.md")).group(1),
      ast.literal_eval(intent.args[0]))
check("intent vocabulary blacklist",
      re.findall(r"`search_duck` intent refuses only the words of `(\w+)\.voc`", answers),
      [v for v in blacklist if (LOCALE / "en-US" / f"{v}.voc").is_file()])
check("fallback priority in the paths table",
      int(re.search(r"Fallback, priority (\d+)", answers).group(1)), priority)
check("fallback priority in the text",
      int(re.search(r"fallback handler with priority (\d+)", answers).group(1)), priority)

# package names
project = read("pyproject.toml")
name = re.search(r'^name = "([^"]+)"', project, re.M).group(1)
skill_id = re.search(r'entry-points\."opm\.skill"\]\n"([^"]+)"', project).group(1)
check("install line", re.search(r"uv pip install --prerelease=allow (\S+)\n",
                                read("README.md")).group(1), name)
config = json.loads(re.search(r"```json\n(.*?)```", answers, re.S).group(1))
check("skill id of the priority override",
      list(config["skills"]["fallbacks"]["fallback_priorities"]), [skill_id])
check("skill id of the settings path",
      re.search(r"mycroft/skills/([^/]+)/settings\.json", read("README.md")).group(1), skill_id)

# sentences
check("en-US intent sentences",
      [r[0].strip("`") for r in rows("docs/voice-commands.md", "English sentences")],
      resource("en-US", "search_duck.intent"))

languages = rows("docs/voice-commands.md", "Languages")
check("leader languages, in order", [r[0].strip("`") for r in languages], list(LEADERS))
for lang_cell, sentence in languages:
    lang = lang_cell.strip("`")
    if (LOCALE / lang).is_dir():
        found = sentence.strip("`") in resource(lang, "search_duck.intent")
        check(f"{lang} sentence is in search_duck.intent", found, True)
    else:
        check(f"{lang} has no locale folder", sentence, "not supported")

explicit = [r[0].strip('"') for r in rows("README.md", "What to say")
            if "duck" in r[0]]
for sentence in explicit:
    check(f"README sentence '{sentence}' fits an en-US template",
          matches(sentence, "en-US"), True)
for sentence, lang in re.findall(r'"([^"]+)" \(([a-z]{2}-[A-Z]{2})\)', read("README.md")):
    check(f"README sentence '{sentence}' fits a {lang} template", matches(sentence, lang), True)

# dialog and vocabulary
dialog = resource("en-US", "no_answer.dialog")
check("no_answer lines",
      re.findall(r'^- "(.*)"$', section("docs/voice-commands.md", "Answers"), re.M), dialog)
not_found = re.findall(r'the DuckDuckGo text, or "([^"]+)"', read("README.md"))
check("README not-found answers are dialog lines",
      [a for a in not_found if a in dialog], not_found)

for file_cell, words in rows("docs/answers.md", "Refused words"):
    file = file_cell.strip("`")
    check(f"en-US {file}", words.split(", "), resource("en-US", file))

required = section("docs/voice-commands.md", "Required words")
check("en-US required words",
      sorted(re.findall(r"`([^`]+)`", re.search(r"In English they are (.*?)\. ", required).group(1))),
      sorted(resource("en-US", "search_duck.required")))
check("locales without search_duck.required",
      re.findall(r"`([a-z]{2}-[A-Z]{2})`", re.search(r"except (.*?)\.\n", required).group(1)),
      sorted(d.name for d in LOCALE.iterdir()
             if (d / "search_duck.intent").is_file() and not (d / "search_duck.required").is_file()))

marked = re.search(r"^The (.*?) files have a note", read("docs/voice-commands.md"), re.M).group(1)
check("machine translated locales",
      sorted(re.findall(r"`([^`]+)`", marked)),
      sorted(d.name for d in LOCALE.iterdir()
             if "machine translation" in (d / "search_duck.intent").read_text(encoding="utf-8")))

if errors:
    print("\nDIFFERENCES")
    print("\n".join(errors))
    sys.exit(1)
print("\npages and source agree")
