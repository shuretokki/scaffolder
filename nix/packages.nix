pkgs: with pkgs; [
  actionlint
  beads
  copier
  gibo
  git
  gitleaks
  just
  just-lsp
  (callPackage ./pkgs/just-shellcheck.nix { })
  lychee
  pinact
  prek
  python3
  reuse
  rumdl
  shellcheck
  typos
  uv
  yamllint
  zizmor
  (callPackage ./pkgs/specscore.nix { })
]
