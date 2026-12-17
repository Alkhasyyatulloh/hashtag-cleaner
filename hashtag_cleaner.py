import argparse, re, sys
def clean_hashtags(text, sort=False, limit=None):
    seen=[]; known=set()
    for raw in re.findall(r"#?([A-Za-z0-9_]+)",text):
        tag="#"+raw.lower()
        if tag not in known: known.add(tag); seen.append(tag)
    if sort: seen.sort()
    return seen[:limit] if limit else seen
def main(argv=None):
    p=argparse.ArgumentParser(description="Clean hashtags")
    p.add_argument("text",nargs="*"); p.add_argument("--sort",action="store_true")
    p.add_argument("--limit",type=int)
    a=p.parse_args(argv)
    text=" ".join(a.text) or sys.stdin.read()
    print(" ".join(clean_hashtags(text,a.sort,a.limit)))
    return 0
if __name__=="__main__": raise SystemExit(main())
