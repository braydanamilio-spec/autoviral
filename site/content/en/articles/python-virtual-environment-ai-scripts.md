---
id: python-venv
title: Python Virtual Environments for Running AI Scripts
description: Use a Python virtual environment to run AI scripts without touching system Python: a decision tree, exact commands and an offline checker.
order: 230
category: workflows
tags: coding|beginners|virtual environment
tagkeys: coding|beginners
flow: Decide>Create venv>Activate>Install>Save the list
glance: Create=python3 -m venv .venv|Check=sys.prefix != sys.base_prefix|If broken=delete and recreate
anchors: Python virtual environment|python venv|externally managed environment|pip install AI script
sources: Python: venv, creation of virtual environments|https://docs.python.org/3/library/venv.html;;Python Packaging User Guide: pip and virtual environments|https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/;;PyPA: Externally managed environments|https://packaging.python.org/en/latest/specifications/externally-managed-environments/;;pip: pip freeze|https://pip.pypa.io/en/stable/cli/pip_freeze/;;pipx documentation|https://pipx.pypa.io/stable/
related: api-key-safety, git-for-ai-coding, review-ai-code, rate-limit-429
level: Beginner
value: A decision tree for venv versus pipx versus nothing, plus a runnable offline script that proves which interpreter is isolated.
format: decision-tree
opening: mistake
date: 2027-02-24
publish_at: 2027-02-24T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

The common mistake is running `pip install` for an AI script straight into the Python your computer already uses. The fix: **give each project its own virtual environment**. In the project folder, create it with `python3 -m venv .venv`, activate it with `source .venv/bin/activate` (Windows: `.venv\Scripts\activate`), then install with `python -m pip install`. If something breaks, delete `.venv` and build it again.

A virtual environment is a folder with its own place for installed packages. The [Python venv documentation](https://docs.python.org/3/library/venv.html) says it is isolated by default from the packages of the base installation. So one project can have the library versions it needs without changing what other projects see.

It is not a security sandbox. A script inside it can still read your files and use your network with your permissions. [Review AI-written code](@guide:review-ai-code) before you run it.

## Decide what you need

Walk down the questions and stop at the first "yes".

```text
1. Are you installing a command-line app you want everywhere (not a library)?
   yes -> consider pipx
2. Did pip refuse with an "externally managed" message?
   yes -> create a venv, do not force it
3. Is this a throwaway experiment?
   yes -> a venv in a temporary folder, delete it after
4. Will the script import anything outside the standard library?
   yes -> one venv per project
5. Standard library only?
   yes -> a venv is optional
```

| Your situation | Choice | Why |
| --- | --- | --- |
| A script that calls an AI service through a library | venv in the project | Versions stay with the project |
| Two projects need different versions of one library | Two venvs | One environment holds one version |
| A finished tool such as a formatter | pipx | It makes an environment per app |
| A short standard-library script | Nothing, or a venv | There is nothing to install |

[pipx](https://pipx.pypa.io/stable/) is for applications you run as commands. It is not a replacement for a project environment where your own code imports libraries.

## Create and activate the environment

macOS and Linux:

```bash
cd my-ai-project
python3 -m venv .venv
source .venv/bin/activate
python -m pip install requests
```

Windows PowerShell:

```powershell
cd my-ai-project
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install requests
```

In the old Command Prompt, run `.venv\Scripts\activate.bat`. With the fish shell, use `source .venv/bin/activate.fish`. `requests` is only an example package, and installing it needs a network connection.

If PowerShell refuses to run the activation script, the Python documentation notes you may need to allow it for your user:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

That changes a Windows security setting for your account. On a work computer, ask the people who manage it first, or skip activation as described below.

When you finish, type `deactivate`. Next time, you only activate again; you do not recreate or reinstall.

Writing `python -m pip` instead of plain `pip` is a useful habit. It installs into whichever interpreter `python` is, so you can check that one thing.

## Skip activation when it gets in the way

Activation is a convenience for your terminal. The documentation says you can instead call the environment's interpreter by its full path:

```bash
.venv/bin/python my_script.py
```

On Windows the path is `.venv\Scripts\python.exe`. This is handy for scheduled jobs and editor tasks, where nobody types `activate`. In an editor, select the interpreter inside `.venv` so the Run button uses the same one as your terminal.

## Check which Python you are really using

Most "module not found" confusion is one interpreter installing and another running. The documented test is that `sys.prefix` differs from `sys.base_prefix` inside a virtual environment.

The program below uses only the standard library and works offline. It reports whether the current interpreter is in a venv, builds a temporary one without pip, asks its interpreter the same question, and removes it. Save it as `venv_check.py`.

```python
import json, os, subprocess, sys, tempfile, venv

PROBE = (
    "import json, sys; print(json.dumps({"
    "'in_venv': sys.prefix != sys.base_prefix, 'prefix': sys.prefix}))"
)

def interpreter(env_dir):
    """Path to the Python inside an environment, without activating it."""
    if os.name == "nt":
        return os.path.join(env_dir, "Scripts", "python.exe")
    return os.path.join(env_dir, "bin", "python")

def probe(python):
    done = subprocess.run([python, "-c", PROBE], capture_output=True, text=True, check=True)
    return json.loads(done.stdout)

def demo():
    print("current interpreter in a venv:", sys.prefix != sys.base_prefix)
    with tempfile.TemporaryDirectory() as tmp:
        env_dir = os.path.join(os.path.realpath(tmp), ".venv")
        venv.EnvBuilder(with_pip=False, symlinks=os.name != "nt").create(env_dir)
        info = probe(interpreter(env_dir))
        assert info["in_venv"]
        assert os.path.samefile(info["prefix"], env_dir)
        with open(os.path.join(env_dir, "pyvenv.cfg"), encoding="utf-8") as f:
            cfg = dict(line.split("=", 1) for line in f if "=" in line)
        cfg = {k.strip(): v.strip() for k, v in cfg.items()}
        print("new environment is a venv:", info["in_venv"])
        print("sees system packages:", cfg["include-system-site-packages"])
    print("temporary environment removed:", not os.path.exists(env_dir))

demo()
```

Run `python3 venv_check.py`. Started from a normal, non-activated interpreter, the output is:

```text
current interpreter in a venv: False
new environment is a venv: True
sees system packages: false
temporary environment removed: True
```

The first line reads `True` if you run it inside an environment. The third line shows that system-wide packages are hidden from the new environment.

## Save and rebuild your dependencies

An environment is disposable. The documentation says not to move or copy it, and not to check it into Git. What you keep is the list of packages.

```bash
python -m pip freeze > requirements.txt
# later, or on another computer, inside a new venv
python -m pip install -r requirements.txt
```

The [pip freeze reference](https://pip.pypa.io/en/stable/cli/pip_freeze/) says the output lists installed packages in requirements format. It also says this is not a lockfile or the result of a dependency solver. A list made on one system may need changes on another.

From Python 3.13, `venv` writes a `.gitignore` inside the environment for Git. With older versions, add `.venv/` to your project's ignore file. See [Git for AI coding](@guide:git-for-ai-coding) for checkpoints.

AI scripts often need an API key. Do not write it into the code or into `requirements.txt`, and do not keep it inside `.venv`. Follow [storing API keys safely](@guide:api-key-safety).

## When pip says the system is externally managed

Some operating systems mark their Python so that pip will not install into it outside a virtual environment. The [packaging specification](https://packaging.python.org/en/latest/specifications/externally-managed-environments/) explains that another tool, usually the system package manager, owns those packages.

Do not reach for `--break-system-packages`. The specification treats that override as risky and warns that mixing tools can break the operating system in the worst case. Create a venv instead. For command-line apps, use pipx.

Also avoid `sudo pip install` to get past a permission error. It puts files where your system expects to be in charge.

## Fix common problems

| Symptom | Likely cause | What to do |
| --- | --- | --- |
| `ModuleNotFoundError` after installing | Installed into another interpreter | Run the checker, then reinstall with `python -m pip` |
| Environment broke after renaming the folder | Environments are not movable | Delete `.venv`, recreate, reinstall from the list |
| Stopped working after a Python upgrade | It points at the old base Python | Recreate it |
| `python` not found on macOS or Linux | The command is `python3` | Create with `python3`; after activation `python` works |
| Install fails while building a package | Python version or build tools | Read the first error line and the package's requirements |

When you ask an AI tool for help, give it the exact error and the output of `python --version`. Remove keys and personal paths first.

## Before you run a script someone gave you

Whether it came from a colleague, a tutorial or an assistant, treat a new script in this order.

First, read the import lines at the top. Anything that is not part of the standard library has to be installed, so this tells you whether you need an environment at all. Note that the name you install can differ from the name you import. Take the install name from the library's own documentation, not from a guess.

Second, look at each package name before installing it. A mistyped or invented name may not exist, or may belong to someone you do not intend to trust. A virtual environment does not protect you from a bad package.

Third, create the environment, install only what the script needs, and run it on a copy of your data. If it works, save the package list next to the code, with a short note of the Python version you used. The next person, including you in six months, will not have to guess.

## Key takeaways

- One project, one `.venv` folder, created before the first install.
- Install with `python -m pip` so you know which interpreter receives the package.
- Keep `requirements.txt`; treat `.venv` as disposable.
- A virtual environment separates packages, not permissions.
- Do not force installs into a system-managed Python.

## Go deeper

**What isolation rests on.** The environment has a `pyvenv.cfg` file. Its `include-system-site-packages` entry is `false` unless you created it with `--system-site-packages`.

**A current pip from the start.** `python3 -m venv --upgrade-deps .venv` upgrades pip while creating the environment. This needs a network connection.

**Where to go next.** If your script calls a hosted model, add [retry with backoff for 429 errors](@guide:rate-limit-429). If you prefer a model on your own machine, see [running a model offline](@guide:local-llm). For data scripts, try [cleaning a messy CSV](@guide:clean-csv). If an assistant writes the script with you, start with a [safe first Claude Code session](@guide:claude-code).

## Frequently asked questions

### Do I need a new virtual environment for every script?

No. Use one per project. Several scripts that share the same libraries can share one environment.

### Can I delete the .venv folder?

Yes, if your own files are not inside it. Keep code outside `.venv` and keep a package list, then recreate it whenever you like.

### Does a venv install a different Python version?

No. It is built on a Python you already have. For another version, install that interpreter first, then create the environment with it.

### Does a virtual environment make an unknown script safe to run?

No. It only separates packages. The script and any package you install run with your user's permissions.
