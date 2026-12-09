"""Check notebook syntax and prevent saved research outputs in a code release."""
import ast
from pathlib import Path
import nbformat

ROOT = Path(__file__).resolve().parents[1]

def main():
    count = 0
    for path in sorted((ROOT / 'codes').glob('*.ipynb')):
        notebook = nbformat.read(path, as_version=4)
        nbformat.validate(notebook)
        for index, cell in enumerate(notebook.cells):
            if cell.get('attachments'):
                raise ValueError(f'{path.name}:{index}: embedded attachments are not allowed')
            if cell.cell_type == 'code':
                ast.parse(cell.source, filename=f'{path.name}:{index}')
                if cell.outputs or cell.execution_count is not None:
                    raise ValueError(f'{path.name}:{index}: clear outputs before publication')
                count += 1
        print(f'PASS {path.name}')
    print(f'Validated {count} code cells; no training or model download performed.')

if __name__ == '__main__':
    main()
