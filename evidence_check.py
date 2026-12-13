"""Generate and verify SHA-256 checksums for individual files."""
import argparse
import hashlib
import hmac
from pathlib import Path


def sha256_file(path: str | Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for chunk in iter(lambda: stream.read(65536), b''):
            digest.update(chunk)
    return digest.hexdigest()


def verify_file(path: str | Path, expected: str) -> bool:
    expected = expected.strip().lower()
    if len(expected) != 64 or any(c not in '0123456789abcdef' for c in expected):
        raise ValueError('Expected a 64-character hexadecimal SHA-256 checksum.')
    return hmac.compare_digest(sha256_file(path), expected)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    hash_cmd = sub.add_parser('hash', help='Print the SHA-256 checksum')
    hash_cmd.add_argument('file')
    verify_cmd = sub.add_parser('verify', help='Compare a file with a known checksum')
    verify_cmd.add_argument('file')
    verify_cmd.add_argument('checksum')
    args = parser.parse_args(argv)
    try:
        if args.command == 'hash':
            print(sha256_file(args.file))
            return 0
        matched = verify_file(args.file, args.checksum)
        print('MATCH' if matched else 'MISMATCH')
        return 0 if matched else 1
    except (OSError, ValueError) as exc:
        parser.exit(2, f'Error: {exc}\n')


if __name__ == '__main__':
    raise SystemExit(main())
