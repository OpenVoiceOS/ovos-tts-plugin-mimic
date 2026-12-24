#!/usr/bin/env python3
"""Compare the README and docs/ with the source files. Standard library only; runs no package code."""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEADERS = ["pt-PT", "pt-BR", "es-CO", "fr-FR", "it-IT", "de-DE",
           "nl-NL", "da-DK", "kab", "hi-IN", "bn-IN", "mwr"]

errors = []
compared = []


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def check(name, documented, source):
    compared.append(name)
    if documented != source:
        errors.append(f"{name}\n  docs:   {documented}\n  source: {source}")


def table(path, header):
    """Rows of the markdown table that starts with the header line."""
    lines = read(path).splitlines()
    start = lines.index(header) + 2
    rows = []
    for line in lines[start:]:
        if not line.startswith("|"):
            break
        rows.append([cell.strip() for cell in line.strip("|").split("|")])
    return rows


def code(cell):
    return cell.strip("`")


def lang_tag(tag):
    base, _, region = tag.partition("-")
    return f"{base}-{region.upper()}" if region else base


source = read("ovos_tts_plugin_mimic/__init__.py")
tree = ast.parse(source)
classes = {n.name: n for n in tree.body if isinstance(n, ast.ClassDef)}


def method(cls, name):
    return next(n for n in classes[cls].body if isinstance(n, ast.FunctionDef) and n.name == name)


def config_keys(cls):
    return {n.args[0].value for n in ast.walk(classes[cls])
            if isinstance(n, ast.Call) and ast.unparse(n.func) == "self.config.get"}


# configuration keys and the default voice
key_rows = table("README.md", "| Key | Default | Effect |")
check("TTS config keys", {code(r[0]) for r in key_rows},
      config_keys("MimicTTSPlugin") | {"voice"})
default_voice = re.search(r'self\.voice = self\.voice or "(\w+)"', source).group(1)
check("TTS config defaults", [(code(r[0]), code(r[1])) for r in key_rows],
      [("voice", default_voice), ("binary", "unset"), ("duration_stretch", "unset")])
g2p_rows = table("docs/g2p.md", "| Key | Default | Effect |")
check("G2P config keys and defaults", {(code(r[0]), code(r[1])) for r in g2p_rows},
      {(key, "unset") for key in config_keys("MimicPhonemesPlugin")})
g2p_methods = {n.name: [a.arg for a in n.args.args[1:]]
               for n in classes["MimicPhonemesPlugin"].body if isinstance(n, ast.FunctionDef)}
for row in table("docs/g2p.md", "| Method | Result |"):
    name, args = re.fullmatch(r"(\w+)\((.*)\)", code(row[0])).groups()
    args = args.split(", ")
    check(f"G2P method {name}", args, g2p_methods.get(name, [])[:len(args)])

# voice catalog, with the conditional trinity entry
catalog, extra = {}, []
for node in tree.body:
    if isinstance(node, ast.Assign) and ast.unparse(node.targets[0]) == "MimicTTSPluginConfig":
        catalog = ast.literal_eval(node.value)
    if isinstance(node, ast.If) and "find_premium_mimic" in ast.unparse(node.test):
        extra.append(ast.literal_eval(node.body[0].value.args[0]))
catalog["en-us"] = catalog["en-us"] + extra
voices = [(lang_tag(lang), v["voice"], v["meta"]["gender"], v["meta"]["display_name"])
          for lang, entries in catalog.items() for v in entries]
check("voice table",
      [(r[0], code(r[1]), r[2], r[3]) for r in
       table("docs/voices.md", "| Language | `voice` | Gender | Display name |")],
      voices)
expected = [(lang, "not supported") for lang in LEADERS if lang not in map(lang_tag, catalog)]
expected += [(lang_tag(lang), ", ".join(f"`{v['voice']}`" for v in entries))
             for lang, entries in catalog.items()]
check("language table",
      [tuple(r) for r in table("docs/voices.md", "| Language | Voices |")], expected)

# search paths of the mimic_tn file, in order
paths = []
for node in method("MimicTTSPlugin", "find_premium_mimic").body:
    for sub in ast.walk(node):
        if isinstance(sub, ast.Call) and ast.unparse(sub.func) == "join" and "mimic_tn" in ast.unparse(sub):
            parts = [ast.unparse(a) for a in sub.args]
            parts = [p.replace("xdg_config_home()", "$XDG_CONFIG_HOME")
                      .replace("get_xdg_base()", "<base_folder>")
                      .replace("data_dir", "<data_dir>").strip("'") for p in parts]
            paths.append("/".join(parts))
        if isinstance(sub, ast.Constant) and str(sub.value).endswith("/mimic_tn"):
            paths.append(sub.value)
check("mimic_tn search paths",
      [code(r[1]) for r in table("docs/mimic-binary.md", "| Order | Path |")], paths)

# the command line of get_tts
args = []
for node in ast.walk(method("MimicTTSPlugin", "get_tts")):
    if isinstance(node, ast.Constant) and isinstance(node.value, str) and re.match(r"^-{1,2}[a-z]+$", node.value):
        args.append(node.value)
command = re.search(r"^mimic -voice .*$", read("docs/synthesis.md"), re.M).group(0)
check("mimic flags", sorted(re.findall(r"(?<![\w<])--?[a-z]+\b", command)), sorted(args))

# entry points
project = tomllib.loads(read("pyproject.toml"))["project"]
entry_points = [(group, name, target.split(":")[1])
                for group, items in project["entry-points"].items() for name, target in items.items()]
check("entry point table",
      [tuple(code(c) for c in r) for r in table("docs/synthesis.md", "| Group | Name | Object |")],
      entry_points)

# every JSON block names a registered plugin and, for TTS, a key the code reads
pages = [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]
blocks = 0
for page in pages:
    for body in re.findall(r"^```json\n(.*?)^```", page.read_text(encoding="utf-8"), re.M | re.S):
        for section, conf in json.loads(body).items():
            names = project["entry-points"][f"opm.{section}"]
            module = conf.pop("module")
            cls = "MimicTTSPlugin" if section == "tts" else "MimicPhonemesPlugin"
            known = config_keys(cls) | ({"voice"} if section == "tts" else set())
            unknown = {k for block in conf.values() for k in block} - known
            if module not in names or set(conf) - {module} or unknown:
                errors.append(f"{page.name}: bad JSON block ({module}, {sorted(conf)}, {sorted(unknown)})")
            blocks += 1
compared.append(f"{blocks} JSON blocks")

# every Python block parses, imports real names and calls real methods
blocks = 0
for page in pages:
    for body in re.findall(r"^```python\n(.*?)^```", page.read_text(encoding="utf-8"), re.M | re.S):
        owners = {}
        for node in ast.walk(ast.parse(body)):
            if isinstance(node, ast.ImportFrom):
                errors.extend(f"{page.name}: no class {a.name}" for a in node.names if a.name not in classes)
            if isinstance(node, ast.Assign) and isinstance(node.value, ast.Call):
                called = ast.unparse(node.value.func)
                if called in classes:
                    owners[node.targets[0].id] = called
        for node in ast.walk(ast.parse(body)):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
                owner = owners.get(ast.unparse(node.func.value))
                if not owner:
                    continue
                if node.func.attr not in [n.name for n in classes[owner].body if isinstance(n, ast.FunctionDef)]:
                    errors.append(f"{page.name}: {owner} has no method {node.func.attr}")
        blocks += 1
compared.append(f"{blocks} Python blocks")

# the .deb that CI installs
workflow = read(".github/workflows/build-tests.yml")
page = read("docs/mimic-binary.md")
check("mimic .deb URL", re.findall(r'https://\S+?\.deb', page),
      [re.search(r'MIMIC_DEB_URL="(\S+?)"', workflow).group(1)])
check("mimic .deb sha256", re.findall(r"\b[0-9a-f]{60,}\b", page),
      [re.search(r'MIMIC_DEB_SHA256="(\w+)"', workflow).group(1)])
check("compile_mimic.sh version", re.search(r"builds Mimic ([\d.]+\d)", page).group(1),
      re.search(r"^MIMIC_VERSION=(\S+)", read("compile_mimic.sh"), re.M).group(1))

# phonetic spelling example
spellings = dict(line.split(": ", 1) for line in
                 read("ovos_tts_plugin_mimic/locale/en-US/phonetic_spellings.txt").split("\n") if line)
word, spelled = re.search(r"it replaces `([^`]+)`\nwith `([^`]+)`", read("docs/synthesis.md")).groups()
check("phonetic spelling example", spelled, spellings.get(word))

# container
dockerfile = read("Dockerfile")
server = read("docs/tts-server.md")
port = re.search(r"^EXPOSE (\d+)", dockerfile, re.M).group(1)
check("container port mapping", set(re.findall(r"-p (\d+):(\d+)", server)), {(port, port)})
check("curl port", set(re.findall(r"localhost:(\d+)", server)), {port})
check("container default voice", re.search(r"The default is `(\w+)`", server).group(1),
      re.search(r"^ARG MIMIC_VOICE=(\w+)", dockerfile, re.M).group(1))
check("compose tag", re.search(r"names the `(\w+)` tag", server).group(1),
      re.search(r"image: \S+:(\w+)", read("docker-compose.yml")).group(1))

# relative links name files that exist
for page in pages:
    for target in re.findall(r"\]\((?!https?://|#)([^)#]+)", page.read_text(encoding="utf-8")):
        if not (page.parent / target).exists():
            errors.append(f"{page.name}: no file {target}")
compared.append("relative links")

print("compared:", "; ".join(compared))
for error in errors:
    print("DIFF:", error)
print(f"check_examples: {len(compared)} comparisons, {len(errors)} differences")
sys.exit(1 if errors else 0)
