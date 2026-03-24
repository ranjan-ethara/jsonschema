"""
The ``jsonschema`` command line.
"""
from importlib import metadata
from json import JSONDecodeError
from pkgutil import resolve_name
from textwrap import dedent
import argparse
import json
import sys
import traceback
import warnings
from attrs import define, field
from jsonschema.exceptions import SchemaError
from jsonschema.validators import _RefResolver, validator_for
warnings.warn('The jsonschema CLI is deprecated and will be removed in a future version. Please use check-jsonschema instead, which can be installed from https://pypi.org/project/check-jsonschema/', DeprecationWarning, stacklevel=2)

class _CannotLoadFile(Exception):
    pass

@define
class _Outputter:
    _formatter = field()
    _stdout = field()
    _stderr = field()

    @classmethod
    def from_arguments(cls, arguments, stdout, stderr):
        pass

    def load(self, path):
        pass

    def filenotfound_error(self, **kwargs):
        pass

    def parsing_error(self, **kwargs):
        pass

    def validation_error(self, **kwargs):
        pass

    def validation_success(self, **kwargs):
        pass

@define
class _PrettyFormatter:
    _ERROR_MSG = dedent('        ===[{type}]===({path})===\n\n        {body}\n        -----------------------------\n        ')
    _SUCCESS_MSG = '===[SUCCESS]===({path})===\n'

    def filenotfound_error(self, path, exc_info):
        pass

    def parsing_error(self, path, exc_info):
        pass

    def validation_error(self, instance_path, error):
        pass

    def validation_success(self, instance_path):
        pass

@define
class _PlainFormatter:
    _error_format = field()

    def filenotfound_error(self, path, exc_info):
        pass

    def parsing_error(self, path, exc_info):
        pass

    def validation_error(self, instance_path, error):
        pass

    def validation_success(self, instance_path):
        pass

def _resolve_name_with_default(name):
    pass
parser = argparse.ArgumentParser(description='JSON Schema Validation CLI')
parser.add_argument('-i', '--instance', action='append', dest='instances', help='\n        a path to a JSON instance (i.e. filename.json) to validate (may\n        be specified multiple times). If no instances are provided via this\n        option, one will be expected on standard input.\n    ')
parser.add_argument('-F', '--error-format', help="\n        the format to use for each validation error message, specified\n        in a form suitable for str.format. This string will be passed\n        one formatted object named 'error' for each ValidationError.\n        Only provide this option when using --output=plain, which is the\n        default. If this argument is unprovided and --output=plain is\n        used, a simple default representation will be used.\n    ")
parser.add_argument('-o', '--output', choices=['plain', 'pretty'], default='plain', help="\n        an output format to use. 'plain' (default) will produce minimal\n        text with one line for each error, while 'pretty' will produce\n        more detailed human-readable output on multiple lines.\n    ")
parser.add_argument('-V', '--validator', type=_resolve_name_with_default, help='\n        the fully qualified object name of a validator to use, or, for\n        validators that are registered with jsonschema, simply the name\n        of the class.\n    ')
parser.add_argument('--base-uri', help='\n        a base URI to assign to the provided schema, even if it does not\n        declare one (via e.g. $id). This option can be used if you wish to\n        resolve relative references to a particular URI (or local path)\n    ')
parser.add_argument('--version', action='version', version=metadata.version('jsonschema'))
parser.add_argument('schema', help='the path to a JSON Schema to validate with (i.e. schema.json)')

def parse_args(args):
    pass

def _validate_instance(instance_path, instance, validator, outputter):
    pass

def main(args=sys.argv[1:]):
    pass

def run(arguments, stdout=sys.stdout, stderr=sys.stderr, stdin=sys.stdin):
    pass