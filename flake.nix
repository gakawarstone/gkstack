{
  description = "gkstack agent skills for Home Manager";

  outputs = { self }: {
    homeManagerModules.default = { config, lib, ... }:
      let
        cfg = config.programs.gkstack;
        skillsDir = ./skills;
        availableSkills = builtins.attrNames (lib.filterAttrs (
          name: kind: kind == "directory" && builtins.pathExists (skillsDir + "/${name}/SKILL.md")
        ) (builtins.readDir skillsDir));
      in
      {
        options.programs.gkstack = {
          enable = lib.mkEnableOption "gkstack agent skills";

          skills = lib.mkOption {
            type = lib.types.listOf (lib.types.enum availableSkills);
            default = [ "unslop" ];
            example = [ "unslop" "grilling" ];
            description = "Skills to install in ~/.agents/skills.";
          };
        };

        config = lib.mkIf cfg.enable {
          home.file = lib.genAttrs' cfg.skills (name:
            lib.nameValuePair ".agents/skills/${name}" {
              source = skillsDir + "/${name}";
            });
        };
      };
  };
}
