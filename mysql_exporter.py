from datetime import datetime
from urllib.parse import quote_plus
import pandas as pd
from sqlalchemy import create_engine, text

DEFAULT_MYSQL_HOST = "127.0.0.1"
DEFAULT_MYSQL_PORT = 3306
DEFAULT_MYSQL_USER = "root"
DEFAULT_MYSQL_PASSWORD = ""
DEFAULT_MYSQL_DB = "sdm_kesehatan_jabar"
DEFAULT_MYSQL_TABLE = "sdm_kesehatan_detail"


def _build_mysql_engine(
    host: str,
    port: int,
    user: str,
    password: str,
    database: str,
):
    safe_user = quote_plus(user.strip())
    safe_pass = quote_plus(password)
    safe_db = database.strip()
    url = f"mysql+pymysql://{safe_user}:{safe_pass}@{host.strip()}:{int(port)}/{safe_db}?charset=utf8mb4"
    return create_engine(url)


def save_dataframe_to_mysql(
    df_data: pd.DataFrame,
    host: str = DEFAULT_MYSQL_HOST,
    port: int = DEFAULT_MYSQL_PORT,
    user: str = DEFAULT_MYSQL_USER,
    password: str = DEFAULT_MYSQL_PASSWORD,
    database: str = DEFAULT_MYSQL_DB,
    table_name: str = DEFAULT_MYSQL_TABLE,
    mode: str = "append",
) -> int:
    """Simpan DataFrame SDM kesehatan ke tabel MySQL di XAMPP."""
    if df_data.empty:
        raise ValueError("Tidak ada data aktif untuk disimpan ke MySQL.")

    clean_table = "".join(
        c if c.isalnum() or c == "_" else "_"
        for c in (table_name or "").strip()
    )
    if not clean_table:
        raise ValueError("Nama tabel MySQL tidak valid.")

    cols_needed = [
        col
        for col in [
            "tahun",
            "nama_kabupaten_kota",
            "wilayah_ringkas",
            "tipe_wilayah",
            "kategori",
            "jumlah",
        ]
        if col in df_data.columns
    ]
    df_to_save = df_data[cols_needed].copy()
    df_to_save["waktu_simpan"] = datetime.now()

    engine = _build_mysql_engine(host, port, user, password, database)

    create_sql = text(f"""
        CREATE TABLE IF NOT EXISTS `{clean_table}` (
            `id` BIGINT AUTO_INCREMENT PRIMARY KEY,
            `tahun` INT NOT NULL,
            `nama_kabupaten_kota` VARCHAR(100) NOT NULL,
            `wilayah_ringkas` VARCHAR(100),
            `tipe_wilayah` VARCHAR(30),
            `kategori` VARCHAR(100) NOT NULL,
            `jumlah` DOUBLE NOT NULL DEFAULT 0,
            `waktu_simpan` DATETIME NOT NULL
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
    """)

    with engine.begin() as conn:
        conn.execute(create_sql)
        if mode == "replace":
            conn.execute(text(f"TRUNCATE TABLE `{clean_table}`;"))

    df_to_save.to_sql(
        name=clean_table,
        con=engine,
        if_exists="append",
        index=False,
        chunksize=500,
    )

    return len(df_to_save)