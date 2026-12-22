{
  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixpkgs-unstable";
    flake-parts.url = "github:hercules-ci/flake-parts";
    systems.url = "github:nix-systems/default";
  };

  outputs =
    inputs@{ flake-parts, ... }:
    flake-parts.lib.mkFlake { inherit inputs; } {
      systems = import inputs.systems;

      perSystem =
        {
          config,
          lib,
          pkgs,
          system,
          ...
        }:
        {
          devShells = {
            default = pkgs.mkShell {
              packages = import ./nix/packages.nix pkgs;
            };

            tests = pkgs.mkShell {
              inputsFrom = [ config.devShells.default ];
              packages = with pkgs; [
                bun
                nodejs_24
              ];
              shellHook = "unset PYTHONPATH";
            };

            copier = pkgs.mkShell {
              packages = with pkgs; [
                copier
                git
              ];
            };
          };

          packages = lib.optionalAttrs (lib.hasSuffix "-linux" system) {
            image = import ./nix/image.nix {
              inherit pkgs;
              inherit (inputs) nixpkgs;
            };
          };
        };
    };
}
