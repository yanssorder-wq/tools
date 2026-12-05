#!/usr/bin/env python3
"""Local NIK format checker. Does not decode or transmit personal information."""
import re

def validate_nik_format(value: str) -> tuple[bool, str]:
    if not isinstance(value, str):
        return False, "Input harus berupa teks."
    if not re.fullmatch(r"[0-9]{16}", value):
        return False, "Format tidak sesuai: NIK harus terdiri dari tepat 16 digit angka."
    return True, "Format 16 digit sesuai. Data kependudukan tidak diverifikasi."

def run() -> None:
    print("\\n[ NIK FORMAT CHECKER ]")
    value = input("Masukkan NIK (diproses lokal): ").strip()
    valid, message = validate_nik_format(value)
    print("\\n[ VALID ]" if valid else "\\n[ INVALID ]")
    print(message)
    if valid:
        print("Nomor: " + value[:4] + "********")
    print("Catatan: pemeriksaan ini tidak mengungkap tanggal lahir, jenis kelamin, atau wilayah.")
