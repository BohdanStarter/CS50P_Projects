import emoji

# pyright: ignore[reportMissingImports]

print(f"Output: {emoji.emojize(str(input('Input: ')), language='alias')}")
