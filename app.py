from flask import Flask, jsonify, render_template, request
from database import get_connection, init_db
from models import StokBarang, buat_model_barang

app = Flask(__name__)
init_db()


def row_ke_model(row):
    return buat_model_barang(
        {
            "jenis": row["jenis"],
            "kode": row["kode"],
            "nama": row["nama"],
            "harga": row["harga"],
            "jumlah_stok": row["jumlah_stok"],
            "batas_menipis": row["batas_menipis"],
            "info_tambahan": row["info_tambahan"],
        }
    )


# --- Route Halaman Web ---

@app.route("/")
def halaman_dashboard():
    return render_template("dashboard.html")


@app.route("/barang")
def halaman_barang():
    return render_template("barang.html")


@app.route("/edit/<kode>")
def halaman_edit_barang(kode):
    return render_template("edit_barang.html", kode=kode)


@app.route("/transaksi")
def halaman_transaksi():
    return render_template("transaksi.html")


# --- Route RESTful API ---

@app.route("/api/stok", methods=["GET"])
def api_daftar_stok():
    try:
        conn = get_connection()
        rows = conn.execute("SELECT * FROM barang ORDER BY id ASC").fetchall()
        conn.close()

        data = [row_ke_model(r).to_dict() for r in rows]
        return jsonify({"status": "sukses", "total": len(data), "data": data}), 200
    except Exception as e:
        return jsonify({"status": "error", "pesan": str(e)}), 500


@app.route("/api/stok/<kode>", methods=["GET"])
def api_detail_stok(kode):
    try:
        conn = get_connection()
        row = conn.execute("SELECT * FROM barang WHERE kode = ?", (kode,)).fetchone()
        conn.close()

        if not row:
            return jsonify({"status": "error", "pesan": f"Barang dengan kode '{kode}' tidak ditemukan"}), 404

        return jsonify({"status": "sukses", "data": row_ke_model(row).to_dict()}), 200
    except Exception as e:
        return jsonify({"status": "error", "pesan": str(e)}), 500


@app.route("/api/stok", methods=["POST"])
def api_tambah_stok():
    try:
        data = request.get_json(silent=True)
        if not data:
            return jsonify({"status": "error", "pesan": "Payload JSON tidak valid"}), 400

        wajib = ["kode", "nama", "harga", "jumlah_stok"]
        if any(field not in data or data[field] in ("", None) for field in wajib):
            return jsonify({"status": "error", "pesan": "Field kode, nama, harga, dan jumlah_stok wajib diisi"}), 400

        model_baru = buat_model_barang(data)
        if model_baru.harga < 0 or model_baru.jumlah_stok < 0:
            return jsonify({"status": "error", "pesan": "Harga dan jumlah_stok tidak boleh negatif"}), 400

        conn = get_connection()
        existing = conn.execute("SELECT id FROM barang WHERE kode = ?", (model_baru.kode,)).fetchone()
        if existing:
            conn.close()
            return jsonify({"status": "error", "pesan": f"Kode barang '{model_baru.kode}' sudah terdaftar"}), 400

        conn.execute(
            """
            INSERT INTO barang (kode, nama, jenis, harga, jumlah_stok, batas_menipis, info_tambahan)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                model_baru.kode,
                model_baru.nama,
                model_baru.jenis,
                model_baru.harga,
                model_baru.jumlah_stok,
                model_baru.batas_menipis,
                model_baru.info_tambahan,
            ),
        )
        conn.commit()
        conn.close()

        return jsonify(
            {
                "status": "sukses",
                "pesan": f"Barang '{model_baru.kode}' berhasil ditambahkan",
                "data": model_baru.to_dict(),
            }
        ), 201
    except Exception as e:
        return jsonify({"status": "error", "pesan": str(e)}), 500


@app.route("/api/stok/<kode>", methods=["PUT"])
def api_edit_stok(kode):
    try:
        data = request.get_json(silent=True)
        if not data:
            return jsonify({"status": "error", "pesan": "Payload JSON tidak valid"}), 400

        conn = get_connection()
        row = conn.execute("SELECT * FROM barang WHERE kode = ?", (kode,)).fetchone()
        if not row:
            conn.close()
            return jsonify({"status": "error", "pesan": f"Barang dengan kode '{kode}' tidak ditemukan"}), 404

        model_lama = row_ke_model(row)
        nama_baru = str(data.get("nama", model_lama.nama)).strip()
        harga_baru = float(data.get("harga", model_lama.harga))
        batas_baru = int(data.get("batas_menipis", model_lama.batas_menipis))
        info_baru = str(data.get("info_tambahan", model_lama.info_tambahan)).strip()

        if not nama_baru or harga_baru < 0 or batas_baru < 0:
            conn.close()
            return jsonify({"status": "error", "pesan": "Data edit tidak valid"}), 400

        conn.execute(
            """
            UPDATE barang
            SET nama = ?, harga = ?, batas_menipis = ?, info_tambahan = ?
            WHERE kode = ?
            """,
            (nama_baru, harga_baru, batas_baru, info_baru, kode),
        )
        conn.commit()

        updated_row = conn.execute("SELECT * FROM barang WHERE kode = ?", (kode,)).fetchone()
        conn.close()

        return jsonify(
            {
                "status": "sukses",
                "pesan": f"Barang '{kode}' berhasil diperbarui",
                "data": row_ke_model(updated_row).to_dict(),
            }
        ), 200
    except Exception as e:
        return jsonify({"status": "error", "pesan": str(e)}), 500


@app.route("/api/stok/<kode>", methods=["DELETE"])
def api_hapus_stok(kode):
    try:
        conn = get_connection()
        row = conn.execute("SELECT * FROM barang WHERE kode = ?", (kode,)).fetchone()
        if not row:
            conn.close()
            return jsonify({"status": "error", "pesan": f"Barang dengan kode '{kode}' tidak ditemukan"}), 404

        conn.execute("DELETE FROM barang WHERE kode = ?", (kode,))
        conn.commit()
        conn.close()

        return jsonify({"status": "sukses", "pesan": f"Barang '{kode}' berhasil dihapus"}), 200
    except Exception as e:
        return jsonify({"status": "error", "pesan": str(e)}), 500


@app.route("/api/stok/<kode>/transaksi", methods=["POST"])
def api_transaksi_stok(kode):
    try:
        data = request.get_json(silent=True)
        if not data:
            return jsonify({"status": "error", "pesan": "Payload JSON tidak valid"}), 400

        aksi = str(data.get("aksi", "")).strip().lower()
        try:
            jumlah = int(data.get("jumlah", 0))
        except (TypeError, ValueError):
            return jsonify({"status": "error", "pesan": "Jumlah transaksi harus berupa angka bulat"}), 400

        if aksi not in ("masuk", "keluar") or jumlah <= 0:
            return jsonify({"status": "error", "pesan": "Aksi harus 'masuk' atau 'keluar', dan jumlah harus lebih dari 0"}), 400

        conn = get_connection()
        row = conn.execute("SELECT * FROM barang WHERE kode = ?", (kode,)).fetchone()
        if not row:
            conn.close()
            return jsonify({"status": "error", "pesan": f"Barang dengan kode '{kode}' tidak ditemukan"}), 404

        stok_saat_ini = int(row["jumlah_stok"])
        if aksi == "masuk":
            stok_akhir = stok_saat_ini + jumlah
        else:
            if jumlah > stok_saat_ini:
                conn.close()
                return jsonify(
                    {
                        "status": "error",
                        "pesan": f"Stok tidak mencukupi. Sisa stok '{kode}' adalah {stok_saat_ini}",
                    }
                ), 400
            stok_akhir = stok_saat_ini - jumlah

        conn.execute("UPDATE barang SET jumlah_stok = ? WHERE kode = ?", (stok_akhir, kode))
        conn.execute(
            """
            INSERT INTO transaksi (kode_barang, aksi, jumlah, stok_akhir)
            VALUES (?, ?, ?, ?)
            """,
            (kode, aksi, jumlah, stok_akhir),
        )
        conn.commit()

        updated_row = conn.execute("SELECT * FROM barang WHERE kode = ?", (kode,)).fetchone()
        conn.close()

        return jsonify(
            {
                "status": "sukses",
                "pesan": f"Transaksi '{aksi}' sebanyak {jumlah} pada '{kode}' berhasil",
                "data": row_ke_model(updated_row).to_dict(),
            }
        ), 200
    except Exception as e:
        return jsonify({"status": "error", "pesan": str(e)}), 500


@app.route("/api/riwayat", methods=["GET"])
def api_riwayat():
    try:
        conn = get_connection()
        rows = conn.execute("SELECT * FROM transaksi ORDER BY id DESC").fetchall()
        conn.close()

        riwayat = [
            {
                "id": r["id"],
                "kode_barang": r["kode_barang"],
                "aksi": r["aksi"],
                "jumlah": r["jumlah"],
                "stok_akhir": r["stok_akhir"],
                "waktu": r["waktu"],
            }
            for r in rows
        ]
        return jsonify({"status": "sukses", "total": len(riwayat), "data": riwayat}), 200
    except Exception as e:
        return jsonify({"status": "error", "pesan": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)