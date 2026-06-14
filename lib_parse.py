import argparse
import datetime

parser = argparse.ArgumentParser()
parser.add_argument('-n', '--nama', required=True, help="Masukkan Nama Anda")
parser.add_argument('-t', '--tanggallahir', required=True, help="Masukkan tanggal lahir anda")
args = parser.parse_args()

tahun_lahir = int(args.tanggallahir.split("-")[2])
tahun_skrg = datetime.datetime.now().year
usia = tahun_skrg - tahun_lahir

if usia < 30 :
    print(f"Terima kasih telah menggunakan panggildicoding.py pada tahun {tahun_skrg} kakak {args.nama}")
else:
    print(f"Terima kasih telah menggunakan panggildicoding.py pada tahun {tahun_skrg} bapak {args.nama}")
