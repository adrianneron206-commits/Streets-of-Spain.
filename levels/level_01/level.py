from pathlib import Path


LEVEL_01_STAGE_BACKGROUNDS: tuple[Path | None, ...] = (
    Path(__file__).resolve().parents[2]
    / "assets"
    / "images"
    / "backgrounds"
    / "streets"
    / "level_01_stage_01.png",
    Path(__file__).resolve().parents[2]
    / "assets"
    / "images"
    / "backgrounds"
    / "streets"
    / "level_01_stage_02.png",
    None,
    None,
    None,
)