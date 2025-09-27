import sys, json, argparse
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file", nargs="?")
    ap.add_argument("-i","--indent", type=int, default=2)
    args = ap.parse_args()
    data = json.load(open(args.file)) if args.file else json.load(sys.stdin)
    print(json.dumps(data, indent=args.indent, ensure_ascii=False))
if __name__ == "__main__":
    main()
