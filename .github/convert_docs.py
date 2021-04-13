#!/usr/bin/python3

import conversion_defaults
from run_conversion import run_conversion

import argparse


def get_args():
    parser = argparse.ArgumentParser(description="Converts source markdown files with embedded LaTeX into markdown"
                                                 " files with embedded images of the compiled LaTeX."
                                                 "Internally uses readme2tex (<https://github.com/leegao/readme2tex>)")
    parser.add_argument('--docs_path', type=str, default=conversion_defaults.DOCS_PATH,
                        help="Location of the directory that should contain the final docs on the machine"
                             " Defaults to {}".format(conversion_defaults.DOCS_PATH))
    parser.add_argument('--src_dir_name', type=str, default=conversion_defaults.SRC_DIR,
                        help="Directory inside the docs directory where the files to be converted are stored."
                             " Defaults to {}".format(conversion_defaults.SRC_DIR))
    parser.add_argument('--src_file_extension', type=str, default=conversion_defaults.SRC_FILE_EXTENSION,
                        help="Extension of the source files inside the source file directory."
                             " Cannot be '.md'."
                             " Defaults to {}".format(conversion_defaults.SRC_FILE_EXTENSION))
    parser.add_argument('--git_username', type=str, default=conversion_defaults.GIT_USERNAME,
                        help="Your Github username."
                             " Defaults to {}".format(conversion_defaults.GIT_USERNAME))
    parser.add_argument('--git_project', type=str, default=conversion_defaults.GIT_USERNAME,
                        help="Your Github project name."
                             " Defaults to {}".format(conversion_defaults.GIT_PROJECT))
    return parser.parse_args()


def convert_docs():
    args = get_args()

    run_conversion(docs_path=args.docs_path,
                   src_dir_name=args.src_dir_name,
                   src_file_extension=args.src_file_extension,
                   git_username=args.git_username,
                   git_project=args.git_project)


if __name__ == '__main__':
    convert_docs()
