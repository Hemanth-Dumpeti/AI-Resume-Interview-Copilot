try:
    import src.rag as rag

    print("Imported successfully!")
    print(dir(rag))

except Exception as e:
    import traceback
    traceback.print_exc()