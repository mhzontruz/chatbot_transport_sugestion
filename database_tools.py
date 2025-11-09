# database_tools.py
import sqlite3
import os
from typing import List, Dict, Any, Optional

# Database file path
DB_PATH = "transportation.db"


def init_database():
    """
    Initialize the database with sample tables if they don't exist
    """
    # Create the database file if it doesn't exist
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Create customers table
    cursor.execute(
        """
    CREATE TABLE IF NOT EXISTS armada (
        id_armada INTEGER PRIMARY KEY AUTOINCREMENT,
        nama_armada VARCHAR(100) NOT NULL,
        jenis_kendaraan VARCHAR(50),
        kapasitas_muatan_kg INTEGER,
        tahun_pembuatan YEAR,
        plat_nomor VARCHAR(20) NOT NULL
    )
    """
    )

    # Create products table
    cursor.execute(
        """
    CREATE TABLE IF NOT EXISTS standard_konsumsi (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_armada INTEGER NOT NULL UNIQUE,
        standard_konsumsi DECIMAL(5,3) NOT NULL,
        FOREIGN KEY (id_armada) REFERENCES armada(id_armada)
    )
    """
    )

    # Create sales table
    cursor.execute(
        """
    CREATE TABLE IF NOT EXISTS lokasi_armada (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_armada INTEGER NOT NULL,
        description_lokasi VARCHAR(255) NOT NULL,
        latitude DECIMAL(10, 7) NOT NULL,
        longitude DECIMAL(10, 7) NOT NULL,
        FOREIGN KEY (id_armada) REFERENCES armada(id_armada)
    )
    """
    )

    # Insert sample data only if tables are empty
    if cursor.execute("SELECT COUNT(*) FROM armada").fetchone()[0] == 0:
        # Insert sample armada
        cursor.executemany(
            "INSERT INTO armada (nama_armada, jenis_kendaraan, kapasitas_muatan_kg, tahun_pembuatan, plat_nomor) VALUES (?, ?, ?, ?, ?)",
            [
                ("Truk Fuso CDE-100", "Truk Kargo", 7000, 2018, "B 1234 CD"),
                ("Truk Hino Dutro 130 HD", "Truk Bak", 5000, 2020, "B 5678 EF"),
                ("Truk Isuzu Elf NLR", "Truk Box", 3500, 2021, "B 9101 GH"),
                ("Pick-up Suzuki Carry", "Pick-up", 800, 2022, "B 1121 IJ"),
                ("Pick-up Mitsubishi L300", "Pick-up", 1000, 2019, "B 3141 KL"),
                ("Minibus Toyota Hiace", "Minibus", 3500, 2021, "B 5161 MN"),
                ("Minibus Isuzu Elf Microbus", "Minibus", 3000, 2020, "B 7181 OP"),
                (
                    "Bus Mercedes-Benz OH 1526",
                    "Bus Pariwisata",
                    5000,
                    2017,
                    "B 9202 QR",
                ),
                ("Bus Hino RK8 R260", "Bus Antar Kota", 5500, 2019, "B 1222 ST"),
                ("Mobil Box Daihatsu Gran Max", "Mobil Box", 500, 2022, "B 3242 UV"),
                ("Mobil Box Wuling Formo Max", "Mobil Box", 600, 2023, "B 5262 WX"),
                ("Truk Tronton Volvo FM", "Truk Heavy Duty", 15000, 2016, "B 7282 YZ"),
                ("Truk Tangki Isuzu GIGA", "Truk Tangki", 10000, 2018, "B 9303 AB"),
                ("Dump Truk Hino Ranger FG", "Dump Truk", 8000, 2020, "B 1323 CD"),
                (
                    "Container Truck Fuso Fighter",
                    "Truk Kontainer",
                    12000,
                    2019,
                    "B 3343 EF",
                ),
                ("Mobil Penumpang Toyota Avanza", "MPV", 1000, 2022, "B 5363 GH"),
                ("Mobil Penumpang Honda Brio", "LCGC", 500, 2023, "B 7383 IJ"),
                ("Mobil Penumpang Daihatsu Xenia", "MPV", 1000, 2021, "B 9404 KL"),
                (
                    "Truk Pendingin Hino Dutro",
                    "Truk Pendingin",
                    4000,
                    2020,
                    "B 1424 MN",
                ),
                ("Trailer Truck Scania R450", "Truk Trailer", 20000, 2017, "B 3444 OP"),
            ],
        )

        # Insert sample standard Konsumsi bahan bakar armada
        cursor.executemany(
            "INSERT INTO standard_konsumsi (id_armada, standard_konsumsi) VALUES (?, ?)",
            [
                (1, 0.300),
                (2, 0.250),
                (3, 0.200),
                (4, 0.125),
                (5, 0.150),
                (6, 0.100),
                (7, 0.110),
                (8, 0.400),
                (9, 0.380),
                (10, 0.120),
                (11, 0.115),
                (12, 0.500),
                (13, 0.480),
                (14, 0.420),
                (15, 0.450),
                (16, 0.080),
                (17, 0.065),
                (18, 0.085),
                (19, 0.280),
                (20, 0.550),
            ],
        )

        # Insert sample salesLokasi armada
        cursor.executemany(
            "INSERT INTO lokasi_armada (id_armada, description_lokasi, latitude, longitude) VALUES (?, ?, ?, ?)",
            [
                (1, "Bundaran HI, Jakarta Pusat", -6.1944000, 106.8229000),
                (2, "Monumen Nasional (Monas), Jakarta Pusat", -6.1754000, 106.8272000),
                (3, "SCBD, Jakarta Selatan", -6.2238000, 106.8097000),
                (4, "Cilandak Town Square, Jakarta Selatan", -6.2825000, 106.7915000),
                (5, "PIK Avenue, Jakarta Utara", -6.1026000, 106.7454000),
                (6, "Kebun Raya Bogor, Bogor", -6.5960000, 106.7997000),
                (7, "Sentul City, Bogor", -6.5360000, 106.8797000),
                (8, "Margo City, Depok", -6.3905000, 106.8329000),
                (9, "Universitas Indonesia, Depok", -6.3608000, 106.8315000),
                (10, "AEON Mall BSD City, Tangerang", -6.3023000, 106.6438000),
                (11, "Summarecon Mall Serpong, Tangerang", -6.2378000, 106.6200000),
                (12, "Bandara Soekarno-Hatta, Tangerang", -6.1256000, 106.6567000),
                (13, "Grand Galaxy City, Bekasi", -6.2570000, 106.9691000),
                (14, "Summarecon Mall Bekasi, Bekasi", -6.2366000, 106.9930000),
                (15, "EJIP Industrial Park, Cikarang, Bekasi", -6.2650000, 107.0300000),
                (16, "Gedung Sate, Bandung", -6.9026000, 107.6187000),
                (17, "Tunjungan Plaza, Surabaya", -7.2657000, 112.7351000),
                (18, "Jalan Malioboro, Yogyakarta", -7.7925000, 110.3659000),
                (19, "Pantai Sanur, Denpasar", -8.7061000, 115.2638000),
                (20, "Istana Maimun, Medan", 3.5786000, 98.6817000),
            ],
        )

    conn.commit()
    conn.close()

    return "Database initialized with sample data."


def execute_sql_query(query: str) -> List[Dict[str, Any]]:
    """
    Execute an SQL query and return the results as a list of dictionaries
    """
    try:
        conn = sqlite3.connect(DB_PATH)
        # Set row_factory to sqlite3.Row to access columns by name
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        cursor.execute(query)

        # Check if this is a SELECT query
        if query.strip().upper().startswith("SELECT"):
            # Fetch all rows and convert to list of dictionaries
            rows = cursor.fetchall()
            result = [{k: row[k] for k in row.keys()} for row in rows]
        else:
            # For non-SELECT queries, return affected row count
            result = [{"affected_rows": cursor.rowcount}]
            conn.commit()

        conn.close()
        return result

    except sqlite3.Error as e:
        return [{"error": str(e)}]


def get_table_schema() -> Dict[str, List[Dict[str, str]]]:
    """
    Get the schema of all tables in the database
    """
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        # Get all table names
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cursor.fetchall()

        schema = {}

        for table in tables:
            table_name = table[0]
            cursor.execute(f"PRAGMA table_info({table_name})")
            columns = cursor.fetchall()

            schema[table_name] = [
                {
                    "name": col[1],
                    "type": col[2],
                    "notnull": bool(col[3]),
                    "pk": bool(col[5]),
                }
                for col in columns
            ]

        conn.close()
        return schema

    except sqlite3.Error as e:
        return {"error": str(e)}


# Function to be used as a tool in the LangGraph agent
def text_to_sql(sql_query: str) -> Dict[str, Any]:
    """
    Execute a SQL query against the database

    Args:
        sql_query: The SQL query to execute

    Returns:
        Dictionary with SQL query and results
    """
    # Make sure the database exists
    if not os.path.exists(DB_PATH):
        init_database()

    # Execute the SQL query
    try:
        results = execute_sql_query(sql_query)
        return {"query": sql_query, "results": results}
    except Exception as e:
        return {"query": sql_query, "results": [{"error": str(e)}]}


def get_database_info() -> Dict[str, Any]:
    """
    Get information about the database schema to help with query construction

    Returns:
        Dictionary with database schema and sample data
    """
    # Make sure the database exists
    if not os.path.exists(DB_PATH):
        init_database()

    # Get the database schema
    schema = get_table_schema()

    # Get sample data for each table (first 3 rows)
    sample_data = {}
    for table_name in schema.keys():
        if isinstance(table_name, str):  # Skip any error entries
            try:
                sample_data[table_name] = execute_sql_query(
                    f"SELECT * FROM {table_name} LIMIT 3"
                )
            except:
                pass

    return {"schema": schema, "sample_data": sample_data}


# Script to create the database when run directly
if __name__ == "__main__":
    prINTEGER(init_database())
    prINTEGER("Database created with sample data.")
