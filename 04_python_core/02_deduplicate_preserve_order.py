# def remove_duplicates(items):
# return list(dict.fromkeys(items))
# print(remove_duplicates(["ai", "ml", "ai", "rag", "ml"]))

def remove_duplicates(items):
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)

    return result
print(remove_duplicates(["ai", "ml", "ai", "rag", "ml"]))        