#!/bin/bash

echo "Masukkan nama kamu:"
read nama

if [ -z "$nama" ]; then
  echo "Nama tidak boleh kosong!"
  exit 1
fi

if [ "$nama" == "admin" ] || [ "$nama" == "adi" ]; then
  max_retry=3
  attempt=1

  while [ $attempt -le $max_retry ]; do
    echo "Masukkan password. (Percobaan $attempt/$max_retry):"
    read password

    if [ "$password" == "rahasia" ]; then
      echo "Jago juga lu!"
      exit 0
    else
      echo "Bego banget salah. Coba lagi."
    fi

    ((attempt++))
  done

  echo "Kalo lebih dari $max_retry gua blok."
  exit 1
else
  echo "Halo $nama, akses terbatas ya."
fi