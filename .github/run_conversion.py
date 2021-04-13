#!/usr/bin/python3

from enum import IntFlag
import logging
from pathlib import PosixPath
import os
import shutil
import subprocess
import sys


logging.basicConfig(level=logging.DEBUG,
                    format='%(asctime)s  [%(levelname)s]  %(message)s',
                    datefmt='%m/%d/%Y %H:%M:%S')


class ExitCode(IntFlag):
    Success = 0
    IllegalSourceExtension = 1
    DirectoryDoesNotExist = 2
    ConversionFailure = 3


def exit_with_code(
        exit_code: ExitCode
) -> None:

    logging.info("Exiting")
    sys.exit(exit_code)


def check_directory_exists(
        directory_path: PosixPath
) -> None:

    if not directory_path.is_dir():
        logging.error("Required directory does not exist: {}".format(directory_path.as_posix()))
        exit_with_code(ExitCode.DirectoryDoesNotExist)


def run_conversion(
        docs_path: str,
        src_dir_name: str,
        src_file_extension: str,
        git_username: str,
        git_project: str
) -> None:

    # Hardcoded constants we have to keep this way (due to how Github & Readme2Tex work):
    out_file_extension = '.md'
    svg_dir_name = 'svgs'
    conversion_command_base = 'python3 -m readme2tex --readme {input_file} --output {output_file}'
    conversion_command_options = '--nocdn'

    # Other constants
    out_file_glob_pattern = '*' + out_file_extension
    src_file_glob_pattern = '*' + src_file_extension
    conversion_command = conversion_command_base + ' ' + conversion_command_options \
        + ' --username ' + git_username + ' --project ' + git_project

    # Create path objects
    docs_path_posix = PosixPath(docs_path)
    src_dir_path = docs_path_posix / src_dir_name
    svg_dir_path = docs_path_posix / svg_dir_name
    out_dir_path = docs_path_posix

    # Check the necessary directories exist
    check_directory_exists(src_dir_path)
    check_directory_exists(out_dir_path)

    # Check the source file extension is not regular markdown
    if src_file_extension == out_file_extension:
        logging.error("The specified source file extension cannot be '{}'".format(out_file_extension))
        exit_with_code(ExitCode.IllegalSourceExtension)

    # Check there are source files and they have the right extension
    all_files_in_src_dir = os.listdir(src_dir_path.as_posix())
    src_files_in_src_dir = sorted(src_dir_path.glob(src_file_glob_pattern))
    if len(src_files_in_src_dir) != len(all_files_in_src_dir):
        logging.warning("Files with an extension that is not '{src_extension}' were found in: {src_dir} - "
                        "These files will not be converted to markdown files"
                        .format(src_extension=src_file_extension, src_dir=src_dir_path.as_posix()))
    if len(src_files_in_src_dir) == 0:
        logging.info("No source files were found in: {} - "
                     "Not converting files - SVG and output files are left untouched (nothing changed)"
                     .format(src_dir_path.as_posix()))
        exit_with_code(ExitCode.Success)

    # Remove the current SVG directory (errors are ignored as this is not a crucial step)
    if svg_dir_path.is_dir():
        logging.info("Removing previous SVG directory and its contents: {}".format(svg_dir_path.as_posix()))
        shutil.rmtree(path=svg_dir_path.as_posix(), ignore_errors=True)

    # Remove the current output files (in case the user deleted a source file)
    out_files = out_dir_path.glob(out_file_glob_pattern)
    for out_file in out_files:
        logging.info("Removing previous output file: {}.".format(out_file.as_posix()))
        try:
            os.remove(out_file.as_posix())
        except OSError as error:
            logging.warning("Removing output file: {out_file} failed with error: {error_msg}"
                            .format(out_file=out_file.as_posix(), error_msg=error))

    # Change directory so that the new SVG directory is generated at the right location
    os.chdir(docs_path_posix.as_posix())

    # Generate the new output and SVG files
    for src_file in src_files_in_src_dir:
        out_file = out_dir_path / (src_file.stem + out_file_extension)
        logging.info("Converting source file '{src_name}' to '{out_name}'"
                     .format(src_name=src_file.name, out_name=out_file.name))
        try:
            command = conversion_command.format(input_file=src_file, output_file=out_file)
            conversion_success = subprocess.run(command.split())
        except FileNotFoundError as error:
            logging.error("An error occurred during the conversion of {file_name}: {error}."
                          .format(file_name=src_file.name, error=error))
            exit_with_code(ExitCode.ConversionFailure)
        else:
            if conversion_success.returncode != 0:
                logging.error("Conversion of '{src_file}' unsuccessful: process returned exit code {exit_code}"
                              .format(src_file=src_file.name, exit_code=conversion_success.returncode))
                exit_with_code(ExitCode.ConversionFailure)
            else:
                logging.info("Successfully converted '{src_name}' to '{out_name}'"
                             .format(src_name=src_file.name, out_name=out_file.name))

    exit_with_code(ExitCode.Success)
