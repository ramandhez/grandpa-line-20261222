"""Grandpa's funny one-liner script."""

from pathlib import Path

LINE = "MY KNEE SAYS IT'S GONNA SNOW, BUT THE THERMOSTAT SAYS SEVENTY-EIGHT, SO EITHER MY LEG IS LYING OR THE HEAT IS HAUNTED. STAY OUT OF THE TOOLSHED. - Grandpa"


def ensure_output_directory(path: Path) -> Path:
    """Ensure output directory exists and return target file path."""
    path.mkdir(parents=True, exist_ok=True)
    return path / "entry.txt"


def main():
    output_file = ensure_output_directory(Path("/output"))
    output_file.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
