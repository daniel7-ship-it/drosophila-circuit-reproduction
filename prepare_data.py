"""Download pinned author inputs, verify hashes, and extract the reduced circuit."""
import ast
import hashlib
import json
from pathlib import Path
from urllib.request import urlretrieve

import pandas as pd


ROOT = Path(__file__).resolve().parent
REVISION = "91bdd1e7dcf193f3e7ca5a8933497fcef63b7960"
TABLE = "2023_03_23_connectivity_630_final.parquet"


def main():
    hashes = json.loads((ROOT / "data/source_hashes.json").read_text())
    sources = ROOT / "sources"
    sources.mkdir(exist_ok=True)
    for name in ("figures.ipynb", TABLE, "LICENSE"):
        path = sources / name
        if not path.exists():
            temporary = path.with_suffix(".download")
            urlretrieve(
                f"https://raw.githubusercontent.com/philshiu/Drosophila_brain_model/{REVISION}/{name}",
                temporary,
            )
            if hashlib.sha256(temporary.read_bytes()).hexdigest() != hashes[name]:
                raise ValueError(f"Checksum mismatch: {name}")
            temporary.replace(path)
        if hashlib.sha256(path.read_bytes()).hexdigest() != hashes[name]:
            raise ValueError(f"Checksum mismatch: {name}")

    notebook = json.loads((sources / "figures.ipynb").read_text(encoding="utf-8"))
    wanted = {"neu_JON_CE", "neu_JON_F", "id_aBN1"}
    groups = {}
    for cell in notebook["cells"]:
        if cell["cell_type"] != "code":
            continue
        try:
            tree = ast.parse("".join(cell["source"]))
        except SyntaxError:
            continue
        for node in tree.body:
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name) and target.id in wanted:
                        groups[target.id] = ast.literal_eval(node.value)
    ids = groups["neu_JON_CE"] + groups["neu_JON_F"] + [groups["id_aBN1"]]
    table = pd.read_parquet(sources / TABLE)
    edges = table[table.Presynaptic_ID.isin(ids) & table.Postsynaptic_ID.isin(ids)]
    if len(set(ids)) != 131 or len(edges) != 170:
        raise ValueError("Unexpected circuit size")
    edges.to_csv(ROOT / "data/edges.csv", index=False)
    (ROOT / "data/neurons.json").write_text(json.dumps(groups, indent=2))
    print(f"Extracted {len(ids)} neurons and {len(edges)} connections")


if __name__ == "__main__":
    main()
