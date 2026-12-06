"""Skrip CLI untuk mengisi data awal (seeding) tabel mahasiswa dan matakuliah."""

import argparse
import datetime
import sys

from pyramid.paster import bootstrap, setup_logging
from sqlalchemy.exc import OperationalError

from .. import models


def setup_models(dbsession) -> None:
    """Menyisipkan data awal Mahasiswa dan Matakuliah secara idempotent.

    Args:
        dbsession: Sesi database SQLAlchemy aktif.
    """
    initial_mahasiswa = [
        {
            'nim': '12345001',
            'nama': 'Budi Santoso',
            'jurusan': 'Teknik Informatika',
            'tanggal_lahir': datetime.date(2004, 5, 12),
            'alamat': 'Jl. Airan Raya No. 10, Lampung Selatan',
        },
        {
            'nim': '12345002',
            'nama': 'Siti Aminah',
            'jurusan': 'Sistem Informasi',
            'tanggal_lahir': datetime.date(2004, 8, 21),
            'alamat': 'Jl. Ryacudu No. 25, Bandar Lampung',
        },
    ]

    for mhs_data in initial_mahasiswa:
        exists = (
            dbsession.query(models.Mahasiswa)
            .filter_by(nim=mhs_data['nim'])
            .first()
        )
        if exists is None:
            dbsession.add(models.Mahasiswa(**mhs_data))

    initial_matakuliah = [
        {
            'kode_mk': 'IF2110',
            'nama_mk': 'Pemrograman Web',
            'sks': 3,
            'semester': 3,
        },
        {
            'kode_mk': 'IF2120',
            'nama_mk': 'Basis Data',
            'sks': 3,
            'semester': 3,
        },
        {
            'kode_mk': 'IF2130',
            'nama_mk': 'Algoritma dan Struktur Data',
            'sks': 4,
            'semester': 3,
        },
        {
            'kode_mk': 'IF3140',
            'nama_mk': 'Rekayasa Perangkat Lunak',
            'sks': 3,
            'semester': 5,
        },
    ]

    for mk_data in initial_matakuliah:
        exists = (
            dbsession.query(models.Matakuliah)
            .filter_by(kode_mk=mk_data['kode_mk'])
            .first()
        )
        if exists is None:
            dbsession.add(models.Matakuliah(**mk_data))


def parse_args(argv):
    """Mem-parsing argumen baris perintah untuk path berkas config .ini."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        'config_uri',
        help='Configuration file, e.g., development.ini',
    )
    return parser.parse_args(argv[1:])


def main(argv=None) -> None:
    """Entry point skrip seeding database."""
    if argv is None:
        argv = sys.argv
    args = parse_args(argv)
    setup_logging(args.config_uri)

    env = bootstrap(args.config_uri)
    try:
        with env['request'].tm:
            dbsession = env['request'].dbsession
            setup_models(dbsession)
        print('Seeding data awal Mahasiswa (2) dan Matakuliah (4) berhasil!')
    except OperationalError:
        print(
            'Pyramid mengalami error koneksi database.\n\n'
            'Pastikan server PostgreSQL berjalan dan migrasi Alembic '
            'sudah diterapkan sebelum menjalankan initialize_db.'
        )
        raise
    finally:
        env['closer']()


if __name__ == '__main__':
    main()

