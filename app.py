# Flask  -> membuat web app
# render_template -> menampilkan file HTML
# request -> mengambil data dari form
from flask import Flask, render_template, request

# import os untuk mengelola file
import os

# secure_filename untuk mengamankan nama file upload
from werkzeug.utils import secure_filename

# inisialisasi aplikasi flask
app = Flask(__name__)

# menentukan folder tempat menyimpan file foto yang diupload
UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# method GET -> menampilkan halaman
# method POST -> menerima data dari form
@app.route("/", methods=["GET", "POST"])
def index():
    nama = ""   # variabel untuk menyimpan nama
    foto = ""   # variabel untuk menyimpan nama file foto

    # jika tombol submit ditekan (method POST)
    if request.method == "POST":
        # mengambil teks nama dari form input
        nama = request.form.get("nama")

        # mengambil file foto dari input form
        file = request.files.get("foto")

        # cek apakah ada file yang dipilih
        if file and file.filename != "":
            # amankan nama file agar tidak berbahaya
            filename = secure_filename(file.filename)

            # simpan file ke folder static/uploads
            file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

            # simpan nama file untuk dikirim ke HTML
            foto = filename

    # mengirim data nama & foto ke index.html
    return render_template("index.html", nama=nama, foto=foto)


# menjalankan aplikasi flask
if __name__ == "__main__":
    app.run(debug=True)
