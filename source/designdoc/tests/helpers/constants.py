import os

class Constants:
    ANSI_RED = '\033[31m'
    ANSI_CLR = '\033[0m'

    # Relative to the repository root
    SOURCE_FOLDER = './source/designdoc/tests/fixtures/sample-project'
    OUTPUT_FOLDER = './source/designdoc/tests/reports'
    OUTPUT_FILE = 'main.pdf'
    OUTPUT_PATH = os.path.join(OUTPUT_FOLDER, OUTPUT_FILE)
    ARGUMENTS = '' \
        '--format=pdf ' \
        '--font-path=./assets/fonts ' \
        '--ignore-system-fonts ' \
        '--root=. '
