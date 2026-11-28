"""Verify Case 08 summary against the repository's AWS smoke verifier."""

import argparse
import contextlib
import importlib.util
import io
import sys
from pathlib import Path
from types import SimpleNamespace

sys.dont_write_bytecode = True


def load_module(name, source):
    spec = importlib.util.spec_from_file_location(name, source)
    if spec is None or spec.loader is None:
        raise ImportError("Could not load {}".format(source))
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--case-repo", required=True, type=Path)
    parser.add_argument("--case-sha", required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[3]

    reports = load_module("reports", args.case_repo.resolve() / "reports.py")
    deploy = load_module("case08_deploy", root / "aws" / "deploy.py")
    handler = load_module("case08_handler", root / "aws" / "handler.py")
    handler.SOURCE_COMMIT = args.case_sha

    response = handler.handler(
        deploy.REQUEST,
        SimpleNamespace(aws_request_id="case08-smoke"),
    )
    print("Handler summary: {}".format(response["summary"]))

    try:
        with contextlib.redirect_stdout(io.StringIO()):
            deploy.verify_response(response, args.case_sha)
    except ValueError as error:
        print("Case 08 response rejected: {}".format(error))
    else:
        print("FAIL: verifier unexpectedly accepted Case 08 response")
        return 1

    baseline_shape = dict(response)
    baseline_shape["summary"] = {"delivered": 1, "pending": 0}
    with contextlib.redirect_stdout(io.StringIO()):
        deploy.verify_response(baseline_shape, args.case_sha)
    print("Baseline two-field summary accepted: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
