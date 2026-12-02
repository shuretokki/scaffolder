pkgs:
let
  checkTools = import ./check-tools.nix pkgs;
  runtimeTools = with pkgs; [
    bashInteractive
    beads
    coreutils
    git
  ];
in
pkgs.dockerTools.buildLayeredImage {
  name = "scaffolder-development";
  tag = "local";

  extraCommands = ''
    mkdir -p bin tmp workspace
    ln -s ${pkgs.bashInteractive}/bin/sh bin/sh
    chmod 1777 tmp
  '';

  config = {
    Cmd = [ "just" "check" ];
    WorkingDir = "/workspace";
    Env = [
      "PATH=${pkgs.lib.makeBinPath (runtimeTools ++ checkTools)}"
      "HOME=/tmp"
      "SSL_CERT_FILE=${pkgs.cacert}/etc/ssl/certs/ca-bundle.crt"
    ];
  };
}
