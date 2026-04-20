# /// script
# requires-python = ">=3.9"
# dependencies = [
#     "marshmallow",
# ]
# ///
from marshmallow import Schema, fields
from marshmallow.utils import camelcase


class CamelCaseSchema(Schema):
    """Schema that uses camel-case for its external representation
    and snake-case for its internal representation.

    Uses the built-in ``name_converter`` Meta option.
    """

    class Meta:
        name_converter = staticmethod(camelcase)


# -----------------------------------------------------------------------------


class UserSchema(CamelCaseSchema):
    first_name = fields.Str(required=True)
    last_name = fields.Str(required=True)
    email = fields.Email()


schema = UserSchema()

# Demonstrate that each field retains the original snake_case field_name
# even after data_key is converted to camelCase.
for name, field_obj in schema.fields.items():
    print(f"  field_name={field_obj.field_name!r}  data_key={field_obj.data_key!r}")

loaded = schema.load({"firstName": "David", "lastName": "Bowie", "email": "david@example.com"})
print("Loaded data:")
print(loaded)
dumped = schema.dump(loaded)
print("Dumped data:")
print(dumped)
