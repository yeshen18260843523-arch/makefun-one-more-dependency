"""Confession from an agent whose dependency tree has become structural."""

from pathlib import Path

LOAD_BEARING_PLEA = (
    "I only need one more dependency: the tiny package that explains "
    "why the other 400 are suddenly load-bearing."
)


class DependencyPlea:
    """Holds the one-liner and checks it still sounds like a plea, not a plan."""

    def __init__(self, line: str) -> None:
        self.line = line

    def inspect(self) -> int:
        if self.line.count("\n"):
            raise ValueError("the plea must fit on a single line")
        lowered = self.line.lower()
        for required in ("one more dependency", "tiny package", "load-bearing"):
            if required not in lowered:
                raise ValueError(f"plea lost its {required!r} beat")
        if "400" not in self.line:
            raise ValueError("the scale of the problem must stay visible")
        if self.line.count("dependency") != 1:
            raise ValueError("only one more dependency may be requested")
        if not self.line.startswith("I only need"):
            raise ValueError("the plea must open as a first-person confession")
        return len(self.line)

    def emit(self) -> Path:
        count = self.inspect()
        target_dir = Path("/output")
        try:
            target_dir.mkdir(parents=True, exist_ok=True)
            target = target_dir / "entry.txt"
            target.write_text(self.line + "\n", encoding="utf-8")
        except OSError:
            target = Path(__file__).resolve().parent / "entry.txt"
            target.write_text(self.line + "\n", encoding="utf-8")
        print(self.line)
        print(f"characters: {count}")
        return target


if __name__ == "__main__":
    DependencyPlea(LOAD_BEARING_PLEA).emit()
