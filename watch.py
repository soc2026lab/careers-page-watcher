import yaml


def load_watch(path="watch.yaml"):
    with open(path) as handle:
        return yaml.safe_load(handle)


def main():
    watch = load_watch()
    for target in watch["targets"]:
        print("checking", target.get("url") or target.get("name"))
    print("notifications via", watch["notify"]["service"])


if __name__ == "__main__":
    main()
