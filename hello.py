"""jack-github 的第一个示例脚本。"""


def greet(name: str = "GitHub") -> str:
    """返回一句问候语。"""
    return f"Hello, {name}!"


def main() -> None:
    print(greet())
    print("这是 jack-github 仓库的第一次运行。")


if __name__ == "__main__":
    main()
