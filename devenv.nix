{
  pkgs,
  lib,
  config,
  inputs,
  ...
}:

{
  # https://devenv.sh/basics/
  env.GREET = "devenv";
  # This keeps the test environment in .venv instead of .devenv/state/venv.
  env.UV_PROJECT_ENVIRONMENT = lib.mkForce "${config.devenv.root}/.venv";

  # https://devenv.sh/packages/
  packages = import ./nix/packages.nix pkgs;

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
  scripts.check.exec = ''
    just check "$@"
  '';
  scripts.lint.exec = ''
    just lint "$@"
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
    typos = {
      enable = true;
      excludes = [ "^\\.beads/" ];
    };
    actionlint.enable = true;
    yamllint.enable = true;
    rumdl.enable = true;
    gitleaks.enable = true;
  };

  # See full reference at https://devenv.sh/reference/options/
}
