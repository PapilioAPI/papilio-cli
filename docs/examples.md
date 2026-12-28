# Papilio CLI examples

## Try the banner

Install the package and preview a startup banner.

```bash
python -m pip install papilio-cli
papilio-cli papilio-taskiq --subtitle "Starting the Taskiq worker" \
  --detail "Entry point=app.tasks:broker"
```

The preview writes to stderr in a terminal and leaves redirected output
alone. `papilio-cli --version` prints only the version to stdout.

```python
from papilio_cli import show_banner

show_banner("papilio-taskiq", subtitle="Starting the Taskiq worker")
```

[Papilio Taskiq](https://github.com/PapilioAPI/papilio-taskiq) and
[Papilio FastAPI](https://github.com/PapilioAPI/papilio-fastapi) use the toolkit in their
own CLI entry points. The preview does not install or invoke either project.
