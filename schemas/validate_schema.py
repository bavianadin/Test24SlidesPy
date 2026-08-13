VALIDATE_SUCCESS_SCHEMA = {
    "type": "object",
    "required": [
        "country_code",
        "vat_number",
        "format_valid",
        "checksum_valid",
        "registration_info",
    ],
    "properties": {
        "country_code": {"type": "string"},
        "vat_number": {"type": "string"},
        "format_valid": {"type": "boolean"},
        "checksum_valid": {"type": "boolean"},
        "registration_info": {
            "type": "object",
            "required": ["is_registered"],
            "properties": {
                "is_registered": {"type": "boolean"},
                "name": {"type": ["string", "null"]},
                "address": {"type": ["string", "null"]},
                "address_parts": {},
                "checked_at": {"type": ["string", "null"]},
            },
            "additionalProperties": True,
        },
        "registration_info_history": {"type": "array"},
    },
    "additionalProperties": True,
}

ERROR_SCHEMA = {
    "type": "object",
    "required": ["message"],
    "properties": {
        "message": {"type": "string"},
        "error": {
            "type": "object",
            "required": ["code", "message"],
            "properties": {
                "code": {"type": "string"},
                "message": {"type": "string"},
            },
            "additionalProperties": True,
        },
        "errors": {"type": "object"},
        "info": {"type": "string"},
        "actions": {"type": "object"},
    },
    "additionalProperties": True,
}
