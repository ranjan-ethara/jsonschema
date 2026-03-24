from __future__ import annotations
from contextlib import suppress
from datetime import date, datetime
from uuid import UUID
import ipaddress
import re
import typing
import warnings
from jsonschema.exceptions import FormatError
_FormatCheckCallable = typing.Callable[[object], bool]
_F = typing.TypeVar('_F', bound=_FormatCheckCallable)
_RaisesType = type[Exception] | tuple[type[Exception], ...]
_RE_DATE = re.compile('^\\d{4}-\\d{2}-\\d{2}$', re.ASCII)

class FormatChecker:
    """
    A ``format`` property checker.

    JSON Schema does not mandate that the ``format`` property actually do any
    validation. If validation is desired however, instances of this class can
    be hooked into validators to enable format validation.

    `FormatChecker` objects always return ``True`` when asked about
    formats that they do not know how to validate.

    To add a check for a custom format use the `FormatChecker.checks`
    decorator.

    Arguments:

        formats:

            The known formats to validate. This argument can be used to
            limit which formats will be used during validation.

    """
    checkers: dict[str, tuple[_FormatCheckCallable, _RaisesType]] = {}

    def __init__(self, formats: typing.Iterable[str] | None=None):
        if formats is None:
            formats = self.checkers.keys()
        self.checkers = {k: self.checkers[k] for k in formats}

    def __repr__(self):
        return f'<FormatChecker checkers={sorted(self.checkers)}>'

    def checks(self, format: str, raises: _RaisesType=()) -> typing.Callable[[_F], _F]:
        """
        Register a decorated function as validating a new format.

        Arguments:

            format:

                The format that the decorated function will check.

            raises:

                The exception(s) raised by the decorated function when an
                invalid instance is found.

                The exception object will be accessible as the
                `jsonschema.exceptions.ValidationError.cause` attribute of the
                resulting validation error.

        """
        pass

    @classmethod
    def cls_checks(cls, format: str, raises: _RaisesType=()) -> typing.Callable[[_F], _F]:
        pass

    @classmethod
    def _cls_checks(cls, format: str, raises: _RaisesType=()) -> typing.Callable[[_F], _F]:
        pass

    def check(self, instance: object, format: str) -> None:
        """
        Check whether the instance conforms to the given format.

        Arguments:

            instance (*any primitive type*, i.e. str, number, bool):

                The instance to check

            format:

                The format that instance should conform to

        Raises:

            FormatError:

                if the instance does not conform to ``format``

        """
        pass

    def conforms(self, instance: object, format: str) -> bool:
        """
        Check whether the instance conforms to the given format.

        Arguments:

            instance (*any primitive type*, i.e. str, number, bool):

                The instance to check

            format:

                The format that instance should conform to

        Returns:

            bool: whether it conformed

        """
        pass
draft3_format_checker = FormatChecker()
draft4_format_checker = FormatChecker()
draft6_format_checker = FormatChecker()
draft7_format_checker = FormatChecker()
draft201909_format_checker = FormatChecker()
draft202012_format_checker = FormatChecker()
_draft_checkers: dict[str, FormatChecker] = dict(draft3=draft3_format_checker, draft4=draft4_format_checker, draft6=draft6_format_checker, draft7=draft7_format_checker, draft201909=draft201909_format_checker, draft202012=draft202012_format_checker)

def _checks_drafts(name=None, draft3=None, draft4=None, draft6=None, draft7=None, draft201909=None, draft202012=None, raises=()) -> typing.Callable[[_F], _F]:
    pass

@_checks_drafts(name='idn-email')
@_checks_drafts(name='email')
def is_email(instance: object) -> bool:
    pass

@_checks_drafts(draft3='ip-address', draft4='ipv4', draft6='ipv4', draft7='ipv4', draft201909='ipv4', draft202012='ipv4', raises=ipaddress.AddressValueError)
def is_ipv4(instance: object) -> bool:
    pass

@_checks_drafts(name='ipv6', raises=ipaddress.AddressValueError)
def is_ipv6(instance: object) -> bool:
    pass
with suppress(ImportError):
    from fqdn import FQDN

    @_checks_drafts(draft3='host-name', draft4='hostname', draft6='hostname', draft7='hostname', draft201909='hostname', draft202012='hostname', raises=ValueError)
    def is_host_name(instance: object) -> bool:
        pass
with suppress(ImportError):
    import idna

    @_checks_drafts(draft7='idn-hostname', draft201909='idn-hostname', draft202012='idn-hostname', raises=(idna.IDNAError, UnicodeError))
    def is_idn_host_name(instance: object) -> bool:
        pass
try:
    import rfc3987
except ImportError:
    with suppress(ImportError):
        from rfc3986_validator import validate_rfc3986

        @_checks_drafts(name='uri')
        def is_uri(instance: object) -> bool:
            pass

        @_checks_drafts(draft6='uri-reference', draft7='uri-reference', draft201909='uri-reference', draft202012='uri-reference', raises=ValueError)
        def is_uri_reference(instance: object) -> bool:
            pass
    with suppress(ImportError):
        from rfc3987_syntax import is_valid_syntax as _rfc3987_is_valid_syntax

        @_checks_drafts(draft7='iri', draft201909='iri', draft202012='iri', raises=ValueError)
        def is_iri(instance: object) -> bool:
            pass

        @_checks_drafts(draft7='iri-reference', draft201909='iri-reference', draft202012='iri-reference', raises=ValueError)
        def is_iri_reference(instance: object) -> bool:
            pass
else:

    @_checks_drafts(draft7='iri', draft201909='iri', draft202012='iri', raises=ValueError)
    def is_iri(instance: object) -> bool:
        pass

    @_checks_drafts(draft7='iri-reference', draft201909='iri-reference', draft202012='iri-reference', raises=ValueError)
    def is_iri_reference(instance: object) -> bool:
        pass

    @_checks_drafts(name='uri', raises=ValueError)
    def is_uri(instance: object) -> bool:
        pass

    @_checks_drafts(draft6='uri-reference', draft7='uri-reference', draft201909='uri-reference', draft202012='uri-reference', raises=ValueError)
    def is_uri_reference(instance: object) -> bool:
        pass
with suppress(ImportError):
    from rfc3339_validator import validate_rfc3339

    @_checks_drafts(name='date-time')
    def is_datetime(instance: object) -> bool:
        pass

    @_checks_drafts(draft7='time', draft201909='time', draft202012='time')
    def is_time(instance: object) -> bool:
        pass

@_checks_drafts(name='regex', raises=re.error)
def is_regex(instance: object) -> bool:
    pass

@_checks_drafts(draft3='date', draft7='date', draft201909='date', draft202012='date', raises=ValueError)
def is_date(instance: object) -> bool:
    pass

@_checks_drafts(draft3='time', raises=ValueError)
def is_draft3_time(instance: object) -> bool:
    pass
with suppress(ImportError):
    import webcolors

    @_checks_drafts(draft3='color', raises=(ValueError, TypeError))
    def is_css21_color(instance: object) -> bool:
        pass
with suppress(ImportError):
    import jsonpointer

    @_checks_drafts(draft6='json-pointer', draft7='json-pointer', draft201909='json-pointer', draft202012='json-pointer', raises=jsonpointer.JsonPointerException)
    def is_json_pointer(instance: object) -> bool:
        pass

    @_checks_drafts(draft7='relative-json-pointer', draft201909='relative-json-pointer', draft202012='relative-json-pointer', raises=jsonpointer.JsonPointerException)
    def is_relative_json_pointer(instance: object) -> bool:
        pass
with suppress(ImportError):
    import uri_template

    @_checks_drafts(draft6='uri-template', draft7='uri-template', draft201909='uri-template', draft202012='uri-template')
    def is_uri_template(instance: object) -> bool:
        pass
with suppress(ImportError):
    import isoduration

    @_checks_drafts(draft201909='duration', draft202012='duration', raises=isoduration.DurationParsingException)
    def is_duration(instance: object) -> bool:
        pass

@_checks_drafts(draft201909='uuid', draft202012='uuid', raises=ValueError)
def is_uuid(instance: object) -> bool:
    pass