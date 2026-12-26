def greet(name: str) -> str:
    return f"Hello, {name.strip() or 'World'}!"


if __name__ == "__main__":
    print(greet("GitHub Actions"))
