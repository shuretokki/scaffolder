pkgs: with pkgs; [
  actionlint
  beads
  copier
  deadnix
  gibo
  git
  gitleaks
  just
  just-lsp
  (callPackage ./pkgs/just-shellcheck.nix { })
  lychee
  nixfmt
  pinact
  prek
  python3
  reuse
  rumdl
  shellcheck
  statix
  typos
  uv
  yamllint
  zizmor
  (callPackage ./pkgs/specscore.nix { })
]
