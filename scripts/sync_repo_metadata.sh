#!/usr/bin/env bash
# Safe Step-2 helper: sync GitHub topics, fill missing description, open PRs for docs/navigation-20261218,
# and optionally tag v1.0.0 releases on flagship repos.
#
# SAFETY: DRY-RUN BY DEFAULT. Prints commands only unless `--apply` is explicitly passed.
# Never deletes branches, never force-pushes, and never modifies frozen evidence files or SHA256SUMS.

set -euo pipefail

APPLY=0
if [[ "${1:-}" == "--apply" ]]; then
  APPLY=1
fi

run_cmd() {
  if [[ "$APPLY" -eq 1 ]]; then
    echo "+ $*"
    "$@"
  else
    echo "[DRY-RUN] $*"
  fi
}

echo "=== 1. Sync GitHub Topics for research repositories ==="
run_cmd gh repo edit SHIN09-git/microstructure-transport-limits \
  --add-topic materials-science --add-topic homogenization --add-topic microstructure --add-topic conductivity --add-topic reproducible-research

run_cmd gh repo edit SHIN09-git/lj-two-site-phase-diagram \
  --add-topic materials-science --add-topic crystallography --add-topic lennard-jones --add-topic interval-arithmetic --add-topic reproducible-research

run_cmd gh repo edit SHIN09-git/obelix-error-floor-audit \
  --add-topic materials-science --add-topic solid-state-electrolytes --add-topic materials-informatics --add-topic lean4 --add-topic reproducible-research

run_cmd gh repo edit SHIN09-git/square-lattice-seven-site-bound \
  --add-topic materials-science --add-topic statistical-mechanics --add-topic phase-separation --add-topic microstructure --add-topic reproducible-research

run_cmd gh repo edit SHIN09-git/pem-load-transfer-audit \
  --add-topic materials-science --add-topic pem-electrolysis --add-topic electrochemistry --add-topic reproducible-research

run_cmd gh repo edit SHIN09-git/hubbard-pair-correlated-disorder \
  --add-topic condensed-matter --add-topic bose-hubbard --add-topic lean4 --add-topic reproducible-research

run_cmd gh repo edit SHIN09-git/mirror3d-partial-ports \
  --add-topic statistical-physics --add-topic disordered-systems --add-topic lean4 --add-topic reproducible-research

run_cmd gh repo edit SHIN09-git/warp-wall-regularization \
  --description "Polar singularity and gradient regularization of a fixed-sphere Alcubierre wall (reproducible proofs and numerical verification)." \
  --add-topic general-relativity --add-topic variational-calculus --add-topic reproducible-research

echo ""
echo "=== 2. Open reviewable PRs for existing docs/navigation-20261218 branches (never force-merge) ==="
for repo in \
  microstructure-transport-limits \
  lj-two-site-phase-diagram \
  hubbard-pair-correlated-disorder \
  prime-error-moment-oscillation \
  prime-sign-correlations \
  dyadic-prime-mean-square \
  contact-process-matrix-obstruction \
  integer-mult-screening-audit \
  null-cone-quantum-gravity-verification; do
  run_cmd gh pr create -R "SHIN09-git/${repo}" \
    --base main --head docs/navigation-20261218 \
    --title "docs: merge 2026-12-18 reading navigation index into main" \
    --body "Brings the curated navigation links from \`docs/navigation-20261218\` onto \`main\` without touching frozen evidence files or hashes."
done

echo ""
echo "=== 3. Optional: create v1.0.0 release anchors on flagship materials repos ==="
echo "# Run manually after reviewing main & merging navigation PRs:"
echo "# gh release create v1.0.0 -R SHIN09-git/microstructure-transport-limits --target main --title 'v1.0.0 — Continuum conductivity limits from microstructure data' --notes 'Frozen v1.0.0 release anchor for the main continuum conductivity package.'"
echo "# gh release create v1.0.0 -R SHIN09-git/lj-two-site-phase-diagram --target main --title 'v1.0.0 — Scale-relaxed planar two-site Lennard-Jones phase diagram & slip barriers' --notes 'Frozen v1.0.0 release anchor for both preprints and interval certificates.'"

if [[ "$APPLY" -eq 0 ]]; then
  echo ""
  echo "Dry-run complete. Re-run with '--apply' after reviewing each command above."
fi
