import everything_search as es


def search():
    try:
        with es.Client() as client:
            print(f"Everything version: {client.version()}")

            print("\nSearching for first 5 '*.py' files, sorted by modified date:")
            search_flags = es.Request.FULL_PATH_AND_FILE_NAME | es.Request.SIZE | es.Request.DATE_MODIFIED
            results = client.search(
                "*.py",
                limit=5,
                flags=search_flags,
                sort=es.Sort.DATE_MODIFIED_DESCENDING
            )
            for item in results:
                size_kb = f"{item.size / 1024:.2f} KB" if item.size is not None else "N/A"
                print(f"- Path: {item.full_path}")
                print(f"  Size: {size_kb}")
                print(f"  Modified: {item.modified_time}")

    except FileNotFoundError:
        print("Error: Everything64.dll not found. Please place it in the correct directory.")
    except es.SDKError as e:
        print(f"An SDK error occurred: {e}")


if __name__ == '__main__':
    search()
