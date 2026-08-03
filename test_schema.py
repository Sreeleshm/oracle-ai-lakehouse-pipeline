from ai.metadata.schema_loader import load_schema

schema = load_schema()

for table, columns in schema.items():

    print("\n")
    print("=" * 60)
    print(table)
    print("=" * 60)

    for column in columns:
        print(column["column"], "-", column["datatype"])

