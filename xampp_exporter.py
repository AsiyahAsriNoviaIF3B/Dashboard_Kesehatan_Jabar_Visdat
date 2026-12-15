from pathlib import Path
from typing import Optional
import pandas as pd

DEFAULT_XAMPP_DIR = r"C:\xampp\htdocs\sdm_kesehatan_exports"


def save_excel_to_xampp(
    df_pivot: pd.DataFrame,
    df_raw: pd.DataFrame,
    target_dir: str = DEFAULT_XAMPP_DIR,
    base_filename: str = "sdm_kesehatan_jabar",
) -> Path:
    """Simpan tabel pivot dan data detail (.xlsx) ke direktori XAMPP."""
    cleaned_dir = (target_dir or "").strip()
    if not cleaned_dir:
        raise ValueError("Folder tujuan XAMPP tidak boleh kosong.")

    out_dir = Path(cleaned_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    safe_name = "".join(
        c if c.isalnum() or c in {"_", "-"} else "_"
        for c in (base_filename or "").strip()
    )
    if not safe_name:
        safe_name = "sdm_kesehatan_jabar"

    file_path = out_dir / f"{safe_name}.xlsx"

    with pd.ExcelWriter(file_path, engine="openpyxl") as writer:
        df_pivot.to_excel(writer, sheet_name="Pivot_Tahunan", index=False)
        df_raw.to_excel(writer, sheet_name="Data_Detail", index=False)

    return file_path


def build_localhost_url(target_dir: str, filename: str) -> Optional[str]:
    """Kembalikan URL http://localhost/... jika folder berada di dalam htdocs."""
    normalized = (target_dir or "").replace("\\", "/").rstrip("/").lower()
    if "/htdocs/" in normalized:
        rel_part = normalized.split("/htdocs/", 1)[1].strip("/")
        return f"http://localhost/{rel_part}/{filename}"
    if normalized.endswith("/htdocs"):
        return f"http://localhost/{filename}"
    return None