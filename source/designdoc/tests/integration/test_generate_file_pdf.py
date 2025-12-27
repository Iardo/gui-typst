import os
import subprocess
import sys
import time

from helpers.constants import Constants
from helpers.pdf_helper import PDF_Helper

class Test_Generate_File_PDF:
    @staticmethod
    def run():
        os.makedirs(Constants.OUTPUT_FOLDER, exist_ok=True)

        for file in os.listdir(Constants.OUTPUT_FOLDER):
            file_name = os.path.splitext(file)[0]

            # Windows
            if '.~lock.designdoc' in file_name:
                print(f'{Constants.ANSI_RED}Error: Another application or process is using the file.{Constants.ANSI_CLR}')
                sys.exit(1)

        for source in os.listdir(Constants.SOURCE_FOLDER):
            subdir1 = os.path.join(Constants.SOURCE_FOLDER, source)
            if not source == 'main.typ':
                continue

            src = subdir1
            out = Constants.OUTPUT_PATH

            result = subprocess.call(f'typst compile {Constants.ARGUMENTS} {src} {out}', shell=True)
            if result != 0:
                print(f'{Constants.ANSI_RED}Error: typst failed to compile {src}{Constants.ANSI_CLR}')
                sys.exit(result)

        if not os.path.isfile(Constants.OUTPUT_PATH):
            print(f'{Constants.ANSI_RED}Error: {Constants.OUTPUT_PATH} was not generated{Constants.ANSI_CLR}')
            sys.exit(1)

        if sys.platform != 'win32':
            print(f'Generated {Constants.OUTPUT_PATH}')
            return

        if os.path.isfile(Constants.OUTPUT_PATH):
            retry=5
            delay=0.5

            is_closed = PDF_Helper.open_file_and_wait_to_close(Constants.OUTPUT_PATH)
            if is_closed:
                for count in range(retry):
                    try:
                        os.remove(Constants.OUTPUT_PATH)
                        print(f'Deleted {Constants.OUTPUT_PATH}')
                        return
                    except PermissionError:
                        print(f'{Constants.ANSI_RED}Error: could not delete {Constants.OUTPUT_PATH} (file may still be locked){Constants.ANSI_CLR}')
                        print(f'Retry ({count})...')
                        time.sleep(delay)


if __name__ == '__main__':
    Test_Generate_File_PDF.run()
