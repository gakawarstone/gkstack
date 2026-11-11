# gkstack

A personal collection of agent skills. Each directory in `skills/` contains a
`SKILL.md` and any files needed by that skill.

## Install

Clone this repository into a permanent location and run:

```sh
make install
```

The installer requires Python 3 and creates symbolic links in
`~/.agents/skills`. Keep the checkout in place: moving or deleting it breaks
the links. Changes to the skills in the checkout take effect through the links.

Existing files, directories, and links that point elsewhere are never replaced.
The installer reports conflicts before creating any links. To migrate an
existing installation, inspect and move the conflicting entries yourself, then
run `make install` again. Run `SKILLS_DIR=/path/to/skills make install` to use a
different destination.

## Update

```sh
make update
```

This runs `git pull --ff-only` for the current branch and then installs any new
skills. It requires a configured upstream branch. Resolve local changes or Git
errors before retrying. It does not update third-party skills from their
original repositories or remove links for skills removed from this checkout.

## Skills

- `grilling`: explore a decision through structured questions.
- `to-tasks`: turn an approved plan into dependency-aware tasks.
- `wizard`: create interactive shell wizards for manual procedures.
- `unslop`: edit text to remove common AI-writing patterns.
- `typst`: guidance for Typst documents and packages.

See [THIRD_PARTY.md](THIRD_PARTY.md) for provenance information.
