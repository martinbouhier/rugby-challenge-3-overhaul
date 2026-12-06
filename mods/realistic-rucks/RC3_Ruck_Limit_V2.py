#!/usr/bin/env python3
"""RC3 Ruck Limit V2: experimental, executable-only patch for the supplied build."""
import argparse
import hashlib
import os
from pathlib import Path
import sys
import tempfile

ORIGINAL = 'd9f112b068625e690c20f4f10e82bf5b37e586f5b16bbddcc26baa4951cfc9e0'
PATCHED = 'fe537f7bc932bfc91d7941692eb423b1a9ff5e807abce6b9312a288e006b348a'
PATCHES = [[5131892, '8d149502000000', '8d141502000000'], [5133780, '8d0c8d02000000', '8d0c0d02000000'], [5140166, '8d149502000000', '8d141502000000'], [5131607, '8d450c508d4b48', 'e9f43b5c009090'], [5140538, '8b57088bc1', 'e949195c00'], [11176272, '00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000', '8b46048b80900000008378380174178b43142b43100343242b43208b53588d049083f80c730c8d450c508d4b48e9dcc3a3ffe911c5a3ff908b45e88b40048b80900000008378380174118b43142b43100343242b432083f80c730a8b570889c8e98ae6a3ffe9c3e7a3ff'], [616, '4985aa00', 'ba85aa00']]

DEFAULT = Path(r"C:\Program Files (x86)\Wicked Witch Software\Rugby Challenge 3\RugbyChallenge3.exe")

def digest(data):
    return hashlib.sha256(data).hexdigest()

def atomic_write(path, data):
    fd, name = tempfile.mkstemp(prefix=path.name + '.', suffix='.tmp', dir=path.parent)
    tmp = Path(name)
    try:
        with os.fdopen(fd, 'wb') as out:
            out.write(data)
            out.flush()
            os.fsync(out.fileno())
        if digest(tmp.read_bytes()) != digest(data):
            raise RuntimeError('No se pudo verificar la escritura temporal.')
        os.replace(tmp, path)
    finally:
        if tmp.exists():
            tmp.unlink()

def main():
    parser = argparse.ArgumentParser(description='RC3 Ruck Limit V2 (experimental).')
    parser.add_argument('--path', type=Path, default=DEFAULT, help='Ruta al RugbyChallenge3.exe')
    options = parser.add_mutually_exclusive_group()
    options.add_argument('--restore', action='store_true', help='Restaurar el ejecutable original')
    options.add_argument('--verify', action='store_true', help='Verificar sin cambiar archivos')
    parser.add_argument('--yes', action='store_true', help='Confirmar sin pregunta interactiva')
    args = parser.parse_args()
    path = args.path.resolve()
    backup = path.with_name(path.name + '.rucklimit-v2.original.bak')
    if not path.is_file():
        raise RuntimeError(f'No se encuentra el ejecutable: {path}. Usa --path si esta en otra carpeta.')
    data = path.read_bytes()
    current = digest(data)
    print('Ejecutable:', path)
    print('SHA-256:', current)
    if args.verify:
        print('Estado:', 'V2 instalado' if current == PATCHED else 'Original compatible' if current == ORIGINAL else 'Version desconocida; no compatible')
        if backup.exists():
            print('Backup:', 'valido' if digest(backup.read_bytes()) == ORIGINAL else 'no coincide')
        return 0 if current in (ORIGINAL, PATCHED) else 1
    if args.restore:
        if current == ORIGINAL:
            print('El ejecutable ya es el original. No se modifico nada.')
            return 0
        if current != PATCHED:
            raise RuntimeError('El ejecutable no coincide con V2; no se sobrescribira.')
        if not backup.is_file() or digest(backup.read_bytes()) != ORIGINAL:
            raise RuntimeError('No hay un backup original valido. No se modifico nada.')
        result = backup.read_bytes()
        print('Se restaurara el ejecutable original. No se tocara la base de datos ni pkcmn.pak.')
    else:
        if current == PATCHED:
            print('V2 ya esta instalado. No se modifico nada.')
            return 0
        if current != ORIGINAL:
            raise RuntimeError('Ejecutable diferente al analizado. No se modifico nada.')
        result = bytearray(data)
        for off, old_hex, new_hex in PATCHES:
            old, new = bytes.fromhex(old_hex), bytes.fromhex(new_hex)
            if len(old) != len(new) or result[off:off+len(old)] != old:
                raise RuntimeError(f'Firma inesperada en offset {off:#x}.')
            result[off:off+len(old)] = new
        result = bytes(result)
        if digest(result) != PATCHED:
            raise RuntimeError('La verificacion del parche fallo.')
        print('Se instalara el parche experimental de limite de ruck (3 en rugby de 15).')
        print('No se tocara la base de datos ni pkcmn.pak.')
    print('Confirma que Rugby Challenge 3 esta completamente cerrado.')
    if not args.yes and input('Escribe SI para continuar: ').strip().upper() != 'SI':
        print('Cancelado. No se modifico nada.')
        return 0
    if digest(path.read_bytes()) != current:
        raise RuntimeError('El ejecutable cambio durante la operacion. Cancelado.')
    if not args.restore:
        if backup.exists():
            if digest(backup.read_bytes()) != ORIGINAL:
                raise RuntimeError('Ya existe un backup diferente; no se sobrescribira.')
        else:
            with backup.open('xb') as out:
                out.write(data)
                out.flush()
                os.fsync(out.fileno())
            if digest(backup.read_bytes()) != ORIGINAL:
                raise RuntimeError('Backup invalido. Ejecutable intacto.')
        print('Backup:', backup)
    atomic_write(path, result)
    expected = ORIGINAL if args.restore else PATCHED
    if digest(path.read_bytes()) != expected:
        raise RuntimeError('No se pudo verificar el archivo final. Conserva el backup.')
    print('Ejecutable original restaurado.' if args.restore else 'RC3 Ruck Limit V2 instalado correctamente.')
    return 0

if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, RuntimeError, EOFError) as exc:
        print('ERROR:', exc, file=sys.stderr)
        sys.exit(1)
