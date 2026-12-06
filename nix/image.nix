{ system ? builtins.currentSystem }:
let
  lock = builtins.fromJSON (builtins.readFile ../devenv.lock);
  wrapper = lock.nodes.${lock.nodes.${lock.root}.inputs.nixpkgs};
  upstream = lock.nodes.${wrapper.inputs.nixpkgs-src};
  wrapperSrc = (builtins.fetchTree wrapper.locked).outPath;
  upstreamSrc = (builtins.fetchTree upstream.locked).outPath;
  pkgs =
    ((import (wrapperSrc + "/flake.nix")).outputs {
      self = { };
      nixpkgs-src = upstreamSrc;
    }).legacyPackages.${system};
  packages = import ./packages.nix pkgs;
  runtimeTools = with pkgs; [ bashInteractive coreutils diffutils ];
in
pkgs.dockerTools.buildLayeredImage {
  name = "scaffolder";
  tag = "contributor";

  extraCommands = ''
    mkdir -p bin etc tmp workspace
    ln -s ${pkgs.bashInteractive}/bin/sh bin/sh
    chmod 1777 tmp
    printf '%s\n' 'root:x:0:0:root:/root:/bin/sh' 'contributor:x:1000:1000:Contributor:/tmp:/bin/sh' > etc/passwd
    printf '%s\n' 'root:x:0:' 'contributor:x:1000:' > etc/group
  '';

  config = {
    Cmd = [ "just" "check" ];
    WorkingDir = "/workspace";
    User = "1000:1000";
    Env = [
      "PATH=/bin:${pkgs.lib.makeBinPath (runtimeTools ++ packages)}"
      "HOME=/tmp"
      "TMPDIR=/tmp"
      "SSL_CERT_FILE=${pkgs.cacert}/etc/ssl/certs/ca-bundle.crt"
    ];
    Labels = {
      "org.opencontainers.image.title" = "Scaffolder contributor environment";
      "io.github.shuretokki.scaffolder.devenv-nixpkgs-revision" = wrapper.locked.rev;
      "io.github.shuretokki.scaffolder.nixpkgs-revision" = upstream.locked.rev;
    };
  };
}
