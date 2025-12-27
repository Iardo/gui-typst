# designdoc

Template of components and theme for design documents written in Typst.

## Requirements

- [Python 3](https://www.python.org/downloads/)
- [Typst 0.15.1](https://github.com/typst/typst/releases)

## Setup

After cloning, create the links for the LLM tools, see [.llms/readme.md](.llms/readme.md).

```sh
.llms/linkdirs.sh    # Linux/macOS
.llms/linkdirs.bat   # Windows
```

## Usage

```sh
python run.py          # list the tasks
python run.py test     # compile the sample document
```

---

## Documentation

- The module is described in [source/designdoc/readme.md](source/designdoc/readme.md).
- A complete example is in [sample-project](source/designdoc/tests/fixtures/sample-project/main.typ).

## Modules

| Module | Description |
| ------ | ----------- |
| [designdoc](source/designdoc/readme.md) | Components and theme for design documents. |

## Version

- Current number in [version](version).
- Changes in [CHANGELOG.md](CHANGELOG.md).

## License

[MIT](LICENSE)

Third party components keep their own licenses, see [licenses/](licenses/).
