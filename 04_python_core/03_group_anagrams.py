def group_anagram(words):
    groups = {}
    for word in words:
        key = "".join(sorted(word))
        if key not in groups:
            groups[key] = []

        groups[key].append(word)
    return list(groups.values())
print(group_anagram(["eat", "tea", "tan", "ate", "nat", "bat"]))