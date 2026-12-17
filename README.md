# hashtag-cleaner

Normalize, deduplicate, and sort hashtags for social posts.

## Features
- Strips punctuation and lowercases tags
- Removes duplicates while keeping first-seen order
- Optional alphabetical sort and count limit
- No external dependencies (Python 3.9+ standard library only)

## Usage

```bash
python3 hashtag_cleaner.py '#Python #python #Data, #AI!'
python3 hashtag_cleaner.py --help
```

## Tests

```bash
python3 -m unittest test_hashtag_cleaner -v
```

## License

MIT
