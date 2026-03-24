import re
from referencing.jsonschema import lookup_recursive_ref
from jsonschema import _utils
from jsonschema.exceptions import ValidationError

def ignore_ref_siblings(schema):
    """
    Ignore siblings of ``$ref`` if it is present.

    Otherwise, return all keywords.

    Suitable for use with `create`'s ``applicable_validators`` argument.
    """
    pass

def dependencies_draft3(validator, dependencies, instance, schema):
    pass

def dependencies_draft4_draft6_draft7(validator, dependencies, instance, schema):
    """
    Support for the ``dependencies`` keyword from pre-draft 2019-09.

    In later drafts, the keyword was split into separate
    ``dependentRequired`` and ``dependentSchemas`` validators.
    """
    pass

def disallow_draft3(validator, disallow, instance, schema):
    pass

def extends_draft3(validator, extends, instance, schema):
    pass

def items_draft3_draft4(validator, items, instance, schema):
    pass

def additionalItems(validator, aI, instance, schema):
    pass

def items_draft6_draft7_draft201909(validator, items, instance, schema):
    pass

def minimum_draft3_draft4(validator, minimum, instance, schema):
    pass

def maximum_draft3_draft4(validator, maximum, instance, schema):
    pass

def properties_draft3(validator, properties, instance, schema):
    pass

def type_draft3(validator, types, instance, schema):
    pass

def contains_draft6_draft7(validator, contains, instance, schema):
    pass

def recursiveRef(validator, recursiveRef, instance, schema):
    pass

def find_evaluated_item_indexes_by_schema(validator, instance, schema):
    """
    Get all indexes of items that get evaluated under the current schema.

    Covers all keywords related to unevaluatedItems: items, prefixItems, if,
    then, else, contains, unevaluatedItems, allOf, oneOf, anyOf
    """
    pass

def unevaluatedItems_draft2019(validator, unevaluatedItems, instance, schema):
    pass

def find_evaluated_property_keys_by_schema(validator, instance, schema):
    pass

def unevaluatedProperties_draft2019(validator, uP, instance, schema):
    pass