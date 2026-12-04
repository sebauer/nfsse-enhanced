"""Puts the nfsse-toolkit modules (le, fsh, qfs, huff, ...) on the import path. They live in toolkit/nfsse/ next
to nfsse/: the git submodule in the repository, a plain folder in the release zip and on the web patcher."""
import os,sys
TOOLKIT=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'toolkit','nfsse')
if not os.path.isfile(os.path.join(TOOLKIT,'le.py')):
    raise ImportError(f'nfsse-toolkit modules not found in {TOOLKIT}\n'
                      '  in a git clone run: git submodule update --init')
if TOOLKIT not in sys.path: sys.path.insert(0,TOOLKIT)
