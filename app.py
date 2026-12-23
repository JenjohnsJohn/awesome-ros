def validate(message, schema):
    unknown=set(message)-set(schema)
    missing=set(schema)-set(message)
    wrong={name for name,kind in schema.items() if name in message and type(message[name]) is not kind}
    return {"unknown":sorted(unknown),"missing":sorted(missing),"wrong_type":sorted(wrong)}
