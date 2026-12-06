pkgs: with pkgs; [
  actionlint
  beads
  copier
  gibo
  git
  gitleaks
  just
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
