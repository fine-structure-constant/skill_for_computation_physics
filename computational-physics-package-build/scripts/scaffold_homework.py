from __future__ import annotations

import argparse
from pathlib import Path


MODULE_TEMPLATES = {
    "__init__.py": '"""Computational physics homework package."""\n',
    "config.py": '''from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ProblemConfig:
    """User-tunable parameters for the computation."""

    output_dir: str = "output"
    seed: int = 42
''',
    "model.py": '''from __future__ import annotations


class ProblemModel:
    """Physical model or numerical problem definition."""

    def __init__(self) -> None:
        pass
''',
    "solver.py": '''from __future__ import annotations

from .config import ProblemConfig


def solve(config: ProblemConfig):
    """Run the core numerical method and return raw results."""
    raise NotImplementedError("Implement the assignment-specific solver.")
''',
    "analysis.py": '''from __future__ import annotations


def summarize_results(results):
    """Compute derived quantities used by the report."""
    return results
''',
    "plotting.py": '''from __future__ import annotations

from pathlib import Path


def plot_results(results, output_path: str | Path) -> Path:
    """Create and save assignment figures."""
    raise NotImplementedError("Implement plotting for this assignment.")
''',
    "io_utils.py": '''from __future__ import annotations

from pathlib import Path

from .config import ProblemConfig


def ensure_output_dir(config: ProblemConfig) -> Path:
    output_dir = Path(config.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir


def build_run_tag(config: ProblemConfig) -> str:
    return f"seed{config.seed}"
''',
}


ENTRY_TEMPLATES = {
    "main.py": '''from __future__ import annotations

from {package}.config import ProblemConfig
from {package}.solver import solve


def main() -> None:
    config = ProblemConfig()
    results = solve(config)
    print(results)


if __name__ == "__main__":
    main()
''',
    "main_for_trace.py": '''from __future__ import annotations

from {package}.config import ProblemConfig
from {package}.solver import solve


def main() -> None:
    config = ProblemConfig()
    results = solve(config)
    print(results)


if __name__ == "__main__":
    main()
''',
    "main_batch.py": '''from __future__ import annotations

from {package}.config import ProblemConfig
from {package}.solver import solve


def main() -> None:
    for seed in (42, 43, 44):
        config = ProblemConfig(seed=seed)
        print(f"running seed={{seed}}")
        solve(config)


if __name__ == "__main__":
    main()
''',
}


def create_project(root: Path, package: str, force: bool) -> list[Path]:
    code_dir = root / "code"
    package_dir = code_dir / package
    created: list[Path] = []

    for directory in (code_dir, package_dir, root / "output"):
        directory.mkdir(parents=True, exist_ok=True)
        created.append(directory)

    for name, content in MODULE_TEMPLATES.items():
        path = package_dir / name
        if path.exists() and not force:
            continue
        path.write_text(content, encoding="utf-8")
        created.append(path)

    for name, template in ENTRY_TEMPLATES.items():
        path = code_dir / name
        if path.exists() and not force:
            continue
        path.write_text(template.format(package=package), encoding="utf-8")
        created.append(path)

    note_path = root / "note.md"
    if force or not note_path.exists():
        note_path.write_text(
            "# 计算物理作业说明\n\n"
            "## 问题描述\n\n"
            "## 答题思路\n\n"
            "## 代码结构\n\n"
            "## 运行方法\n\n"
            "## 输出文件\n\n"
            "## 结果描述与讨论\n\n"
            "## 调试建议\n",
            encoding="utf-8",
        )
        created.append(note_path)

    return created


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Create a modular computational physics homework package."
    )
    parser.add_argument("package", help="Package name, for example Ising or BPNetwork.")
    parser.add_argument(
        "--root",
        default=".",
        help="Project root where code/, output/, and note.md should be created.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing scaffold files.",
    )
    args = parser.parse_args()

    created = create_project(Path(args.root), args.package, args.force)
    for path in created:
        print(path)


if __name__ == "__main__":
    main()
