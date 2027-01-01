set dotenv-load := true

python := "python3"
export LEAN_NUM_THREADS := "1"

[doc("Show the repository recipes.")]
default:
    @just --list

[doc("Fetch the pinned reference plugin Mathlib cache.")]
cache:
    @cd dsls/nbdsl && lake exe cache get

[doc("Build the core worker and complete reference plugin.")]
build:
    @cd worker && lake build nbdsl_worker
    @cd dsls/nbdsl && lake build NbDsl

[doc("Run the complete repository product checks.")]
test: build
    @python3 scripts/release_projection.py check
    @just -f ~/ai-review-ci/justfiles/lean.just -d worker lean-no-sorry
    @just -f ~/ai-review-ci/justfiles/lean.just -d dsls/nbdsl lean-no-sorry
    @! grep -rn '^import NbDsl' worker/ --include='*.lean' || \
        { echo 'BOUNDARY: the core must never import DSL modules'; exit 1; }
    @just -f ~/ai-review-ci/justfiles/python.just -d nbdsl_kernel _mypy
    @python3 nbdsl_kernel/tests/roundtrip.py --core-only
    @python3 nbdsl_kernel/tests/roundtrip.py
    @JUPYTER_DATA_DIR="$(mktemp -d)"; export JUPYTER_DATA_DIR; \
      trap 'rm -rf "$JUPYTER_DATA_DIR"' EXIT; \
      uv run --isolated --no-project --with build --with pyyaml \
        --with-editable './nbdsl_kernel[test]' sh -c \
        'python -m nbdsl_kernel.install --project "$PWD/dsls/nbdsl" && \
         python -m pytest nbdsl_kernel/tests/test_worker_resolve.py \
           nbdsl_kernel/tests/test_identity.py \
           nbdsl_kernel/tests/test_native_v2.py \
           nbdsl_kernel/tests/test_native_session.py \
           nbdsl_kernel/tests/test_request_controls.py \
           nbdsl_kernel/tests/test_cas_display.py \
           nbdsl_kernel/tests/test_restart.py \
           nbdsl_kernel/tests/test_inspect.py \
           nbdsl_kernel/tests/test_roundtrip_cleanup.py && \
         python -m pytest conformance/test_semantic.py -k nbdsl'

[private]
_conformance:
    @{{python}} -m pytest conformance/test_semantic.py -k nbdsl

[doc("Run the existing CAS consumer semantic journeys.")]
conformance-external:
    @{{python}} -m pytest conformance/test_semantic.py -k casdsl

[private]
test-commit:
    @ai-review-ci local-check --scope staged

[private]
test-ci: test

[private]
test-push:
    @ai-review-ci local-check --scope push
