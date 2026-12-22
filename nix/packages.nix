pkgs: with pkgs; [
  actionlint
  beads
  copier
  gibo
  git
  gitleaks
  just
  just-lsp
  lychee
  pinact
  prek
  python3
  reuse
  rumdl
  typos
  uv
  yamllint
  zizmor
  (callPackage ./pkgs/specscore.nix { })
]
