"""Fetch the pinned MuJoCo scene and verify the pretrained locomotion policy."""
import hashlib
import json
from pathlib import Path
import subprocess
from urllib.request import urlretrieve

ROOT = Path(__file__).resolve().parent
REVISION = "b02fdea4902c2b93b7d34a83a6f05da4ececb7d3"


def main():
    checkout = ROOT / "upstream"
    if not checkout.exists():
        subprocess.run([
            "git", "clone", "--filter=blob:none", "--no-checkout",
            "https://github.com/pollen-robotics/microduck_rl.git", str(checkout),
        ], check=True)
        subprocess.run(["git", "-C", str(checkout), "checkout", "--detach", REVISION], check=True)
    revision = subprocess.check_output(["git", "-C", str(checkout), "rev-parse", "HEAD"], text=True).strip()
    if revision != REVISION:
        raise ValueError(f"Expected upstream scene revision {REVISION}, got {revision}")

    policy = ROOT / "models/velstand.onnx"
    provenance = json.loads((policy.parent / "provenance.json").read_text(encoding="utf-8"))
    candidate = policy
    if not policy.exists():
        candidate = policy.with_suffix(".download")
        urlretrieve(
            f"https://huggingface.co/{provenance['repository']}/resolve/"
            f"{provenance['resolved_revision']}/velstand.onnx", candidate,
        )
    if hashlib.sha256(candidate.read_bytes()).hexdigest() != provenance["model_sha256"]:
        raise ValueError(f"Locomotion policy checksum mismatch: {candidate}")
    if candidate != policy:
        candidate.replace(policy)


if __name__ == "__main__":
    main()
