{
  pkgs,
  lib,
  config,
  inputs,
  ...
}:

let
  # This package comes from the flake input, reusing the build that beads_rust ships.
  br = inputs.beads_rust.packages.${pkgs.stdenv.hostPlatform.system}.default;
  okf-rs = pkgs.stdenvNoCC.mkDerivation rec {
    pname = "okf-rs";
    version = "0.8.0";
    src = pkgs.fetchurl {
      url = "https://github.com/jyjeanne/okf-rs/releases/download/${version}/okf-rs-x86_64-unknown-linux-musl.tar.gz";
      sha256 = "f59e6fc26a63d3b0546c39a1b0e09bb86b6015c69338d582706ede499376247e";
    };
    sourceRoot = ".";
    installPhase = ''
      install -Dm755 okf-rs $out/bin/okf-rs
    '';
  };
in
{
  # https://devenv.sh/basics/
  env.GREET = "devenv";
  # This keeps the test environment in .venv instead of .devenv/state/venv.
  # The docs check skips .venv, and it flags the license files of installed packages elsewhere.
  # To undo, remove this line and let uv use the devenv environment.
  env.UV_PROJECT_ENVIRONMENT = lib.mkForce "${config.devenv.root}/.venv";

  # https://devenv.sh/packages/
  packages = [
    pkgs.git
    pkgs.copier
    pkgs.reuse
    pkgs.typos
    pkgs.openspec
    br
    okf-rs
    pkgs.actionlint
    pkgs.zizmor
    pkgs.pinact
    pkgs.yamllint
    pkgs.lychee
    pkgs.rumdl
    pkgs.gitleaks
  ];

  # https://devenv.sh/languages/
  # languages.rust.enable = true;
  languages.python = {
    enable = true;
    uv.enable = true;
  };

  # https://devenv.sh/processes/
  # processes.dev.exec = "${lib.getExe pkgs.watchexec} -n -- ls -la";

  # https://devenv.sh/services/
  # services.postgres.enable = true;

  # https://devenv.sh/scripts/
  scripts.hello.exec = ''
    echo hello from $GREET
  '';
  scripts.test-update.exec = ''
    uv run --project "$DEVENV_ROOT/tests" pytest "$DEVENV_ROOT/tests" "$@"
  '';

  # https://devenv.sh/basics/
  enterShell = ''
    hello         # Run scripts directly
    git --version # Use packages
  '';

  # https://devenv.sh/tasks/
  # tasks = {
  #   "myproj:setup".exec = "mytool build";
  #   "devenv:enterShell".after = [ "myproj:setup" ];
  # };

  # https://devenv.sh/tests/
  enterTest = ''
    echo "Running tests"
    git --version | grep --color=auto "${pkgs.git.version}"
  '';

  # https://devenv.sh/git-hooks/
  # git-hooks.hooks.shellcheck.enable = true;
  git-hooks.hooks = {
    reuse.enable = true;
    typos.enable = true;
    actionlint.enable = true;
    yamllint.enable = true;
    rumdl.enable = true;
    gitleaks.enable = true;
  };

  # See full reference at https://devenv.sh/reference/options/
}
