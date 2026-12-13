# Evidence Check

A small Python command-line utility to calculate and verify SHA-256 file checksums. Useful for checking whether a file matches a previously recorded digest.

## Requirements

Python 3.10 or newer. No external packages or network access required.

## Usage

From the repository directory, run:

```sh
python evidence_check.py hash README.md
python evidence_check.py verify sample.txt ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
```

The verification example assumes `sample.txt` contains exactly the three bytes `abc` with no newline. Use your own file and its known checksum in practice.

Exit codes: `0` for success or match, `1` for mismatch, `2` for invalid input or file errors.

## Tests

```sh
python -m unittest discover -s tests -v
```

## Limitations

A matching checksum indicates that the file matches the supplied digest; it does not prove the file's origin, safety, or authenticity. Obtain expected checksums from a trusted source. This utility does not provide signatures or tamper-proof storage.

## License

MIT. See [LICENSE](LICENSE).
