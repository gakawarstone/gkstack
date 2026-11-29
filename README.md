# gkstack

A personal collection of agent skills. Each directory in `skills/` contains a
`SKILL.md` and any files needed by that skill.

## Install with Home Manager

Add `gkstack` to the inputs of your configuration flake. Use the local checkout
with `path:/absolute/path/to/gkstack`, or use `github:gakawarstone/gkstack` once
the flake is on GitHub.

```nix
inputs.gkstack.url = "path:/absolute/path/to/gkstack";
```

Include `gkstack` in your flake's `outputs` arguments and add the following entries
to the Home Manager `modules` list. On NixOS with integrated Home Manager, add them
to `home-manager.sharedModules` or to an individual user's `imports`.

```nix
gkstack.homeManagerModules.default
{
  programs.gkstack = {
    enable = true;
    skills = [ "unslop" "grilling" ];
  };
}
```

Omit `skills` to install just `unslop`. Listing a skill installs it with its
existing invocation policy. For example, `grilling` still requires an explicit
call in Codex.

When switching installers, remove entries for the selected skills from any old
Home Manager module. Move any local copies or unmanaged links for those names out
of `~/.agents/skills` before activating the new configuration.

For a Git input, run `nix flake update gkstack` from your configuration's checkout
to update the pin. Activate with `home-manager switch --flake .` for standalone
Home Manager or `sudo nixos-rebuild switch --flake .` for NixOS integration.

## Install with Make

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

## Update with Make

```sh
make update
```

This runs `git pull --ff-only` for the current branch and then installs any new
skills. It requires a configured upstream branch. Resolve local changes or Git
errors before retrying. It does not update third-party skills from their
original repositories or remove links for skills removed from this checkout.

## Skills

Skills have two invocation modes:

- **Automatic**: `unslop` is available for automatic selection; its description
  asks the agent to apply it when writing.
- **Explicit in Codex**: `grilling`, `to-tasks`, `typst`, and `wizard` are used
  when invoked by name, for example as `$to-tasks`.

Automatic selection makes a skill available; it does not guarantee that the
full instructions are always loaded or applied on every turn. In Codex, set
`policy.allow_implicit_invocation: false` in `agents/openai.yaml` for an explicit
skill. Other agents may interpret this policy differently. All five skills are
installed by `make install`; explicit invocation and leaving a skill uninstalled
are different things.

See [THIRD_PARTY.md](THIRD_PARTY.md) for provenance information.
