"""Recompute released-data analysis and IAA only; never run model generation."""
from pathlib import Path
import argparse
import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = [
    "HalluScore_Statistical_Analysis.ipynb",
    "HalluScore_Inter_Annotator_Agreement.ipynb",
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--from-notebooks-dir", action="store_true", help="Test path resolution from notebooks/ rather than the repository root")
    args = parser.parse_args()
    cwd = ROOT / "notebooks" if args.from_notebooks_dir else ROOT
    for name in NOTEBOOKS:
        path = ROOT / "notebooks" / name
        print(f"Executing {name} from {cwd.name} ...", flush=True)
        notebook = nbformat.read(path, as_version=4)
        client = NotebookClient(notebook, timeout=600, kernel_name="python3", allow_errors=False, resources={"metadata": {"path": str(cwd)}})
        client.execute()
        nbformat.validate(notebook)
        nbformat.write(notebook, path)
        n_code = sum(cell.cell_type == "code" for cell in notebook.cells)
        print(f"PASS: {name} ({n_code} code cells)", flush=True)
    print(f"Results written to {ROOT / 'results'}", flush=True)


if __name__ == "__main__":
    main()
