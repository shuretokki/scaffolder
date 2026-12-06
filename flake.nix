{
  inputs = {
    nixpkgs.url = "github:cachix/devenv-nixpkgs/rolling";
    flake-parts.url = "github:hercules-ci/flake-parts";
    systems.url = "github:nix-systems/default";
    devenv.url = "github:cachix/devenv";
    devenv.inputs.nixpkgs.follows = "nixpkgs";
  };

  nixConfig = {
    extra-trusted-public-keys = "devenv.cachix.org-1:w1cLUi8dv3hnoSPGAuibQv+f9TZLr6cv/Hm9XgU50cw=";
    extra-substituters = "https://devenv.cachix.org";
  };

  outputs =
    inputs@{ flake-parts, ... }:
    flake-parts.lib.mkFlake { inherit inputs; } {
      systems = import inputs.systems;

      perSystem =
        {
          inputs',
          lib,
          pkgs,
          system,
          ...
        }:
        {
          devShells.default = pkgs.mkShell {
            packages = [ inputs'.devenv.packages.devenv ];
          };

          devShells.copier-setup = pkgs.mkShell {
            packages = [
              pkgs.devenv
              pkgs.copier
              pkgs.git
            ];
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
